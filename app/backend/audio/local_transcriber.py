from __future__ import annotations

import re
from pathlib import Path

from app.backend.contracts import AudioAnalysis, AudioSegment
from app.backend.ingest.scanner import probe_media


class LocalSidecarTranscriber:
    id = "local_sidecar_transcriber"
    name = "Local sidecar transcriber"

    def transcribe(self, audio_file: str) -> AudioAnalysis:
        path = Path(audio_file)
        duration = self._duration(path)
        text = self._read_sidecar_text(path) or f"Audio pendiente de transcripcion para {path.stem}."
        sentences = split_sentences(text)
        segment_duration = max(1.0, duration / max(len(sentences), 1))
        segments: list[AudioSegment] = []
        cursor = 0.0
        for index, sentence in enumerate(sentences, start=1):
            end = duration if index == len(sentences) else min(duration, cursor + segment_duration)
            if end <= cursor:
                end = cursor + 1.0
            keywords = extract_keywords(sentence)
            segments.append(
                AudioSegment(
                    id=f"seg_{index:03d}",
                    start_sec=round(cursor, 3),
                    end_sec=round(end, 3),
                    text=sentence,
                    keywords=keywords,
                    visual_intent=" ".join(keywords) if keywords else sentence,
                )
            )
            cursor = end
        analysis = AudioAnalysis(
            audio_file=str(path),
            duration_sec=round(max(duration, segments[-1].end_sec), 3),
            language="es",
            segments=segments,
        )
        analysis.validate()
        return analysis

    @staticmethod
    def _duration(path: Path) -> float:
        metadata = probe_media(path)
        if metadata and metadata.get("duration_sec"):
            return float(metadata["duration_sec"])
        return 12.0

    @staticmethod
    def _read_sidecar_text(path: Path) -> str:
        candidates = [
            path.with_suffix(".txt"),
            path.with_suffix(".transcript.txt"),
            path.parent / "transcript.txt",
        ]
        for candidate in candidates:
            if candidate.exists():
                return candidate.read_text(encoding="utf-8").strip()
        return ""


def split_sentences(text: str) -> list[str]:
    parts = [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", text) if part.strip()]
    return parts or [text.strip() or "Audio sin texto disponible."]


def extract_keywords(text: str, limit: int = 6) -> list[str]:
    stopwords = {
        "para",
        "pero",
        "como",
        "cuando",
        "donde",
        "desde",
        "hasta",
        "porque",
        "esta",
        "este",
        "estos",
        "estas",
        "tienes",
        "tiene",
        "con",
        "sin",
        "una",
        "uno",
        "las",
        "los",
        "del",
        "que",
        "por",
        "audio",
    }
    words = re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", text.lower())
    keywords: list[str] = []
    for word in words:
        if len(word) < 4 or word in stopwords or word in keywords:
            continue
        keywords.append(word)
        if len(keywords) >= limit:
            break
    return keywords

