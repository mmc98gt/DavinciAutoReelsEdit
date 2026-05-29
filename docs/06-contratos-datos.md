# Contratos de Datos

## Principio

Cada etapa debe producir datos inspeccionables y versionables. Estos contratos permiten depurar sin abrir Resolve y facilitan cambiar proveedores sin romper el sistema.

Los ejemplos siguientes son esquemas documentales, no implementacion.

## ProjectConfig

```json
{
  "schema_version": "0.1",
  "project": {
    "name": "Reel gimnasio disciplina",
    "root_path": "C:/proyectos/reel-gym",
    "created_at": "2026-05-29T10:00:00+02:00"
  },
  "media": {
    "raw_video_folder": "C:/proyectos/reel-gym/brutos",
    "main_audio_file": "C:/proyectos/reel-gym/audio/voz.wav",
    "music_file": null
  },
  "timeline": {
    "fps": 30,
    "resolution": "1080x1920",
    "duration_mode": "audio",
    "platform_preset": "reels"
  },
  "mode": {
    "provider_policy": "hybrid",
    "privacy": "confirm_before_cloud_upload"
  }
}
```

## AudioAnalysis

```json
{
  "schema_version": "0.1",
  "audio_file": "C:/proyectos/reel-gym/audio/voz.wav",
  "duration_sec": 31.4,
  "language": "es",
  "segments": [
    {
      "id": "seg_001",
      "start_sec": 0.0,
      "end_sec": 2.8,
      "text": "La disciplina no aparece cuando tienes ganas.",
      "keywords": ["disciplina", "ganas"],
      "visual_intent": "persona entrenando con concentracion y esfuerzo"
    }
  ],
  "beats": []
}
```

## VisualAnalysis

```json
{
  "schema_version": "0.1",
  "source_file": "C:/proyectos/reel-gym/brutos/clip_001.mp4",
  "file_hash": "sha256:...",
  "metadata": {
    "duration_sec": 18.7,
    "fps": 30,
    "resolution": "3840x2160"
  },
  "scenes": [
    {
      "scene_id": "clip_001_s001",
      "start_sec": 4.2,
      "end_sec": 7.1,
      "caption": "Atleta levantando pesas en plano cerrado.",
      "tags": ["gimnasio", "pesas", "esfuerzo"],
      "scores": {
        "quality": 0.82,
        "motion": 0.71,
        "face_presence": 0.34,
        "stability": 0.67
      },
      "assets": {
        "thumbnail": "cache/thumbs/clip_001_s001.jpg",
        "embedding_id": "vec_001"
      }
    }
  ]
}
```

## EditDecisionPlan

```json
{
  "schema_version": "0.1",
  "timeline": {
    "name": "AUTO_REEL_2026_05_29",
    "fps": 30,
    "resolution": "1080x1920",
    "duration_sec": 31.4
  },
  "audio_main": {
    "file": "C:/proyectos/reel-gym/audio/voz.wav",
    "track": 1,
    "record_sec": 0.0
  },
  "video_edits": [
    {
      "segment_id": "seg_001",
      "source_file": "C:/proyectos/reel-gym/brutos/clip_001.mp4",
      "source_in_sec": 4.2,
      "source_out_sec": 7.0,
      "record_in_sec": 0.0,
      "record_out_sec": 2.8,
      "track": 1,
      "fit": "trim_to_segment",
      "confidence": 0.86,
      "reason": "Coincide con disciplina y muestra esfuerzo fisico claro.",
      "alternatives": ["clip_003_s002", "clip_007_s004"]
    }
  ],
  "markers": [
    {
      "time_sec": 0.0,
      "color": "Green",
      "name": "Hook",
      "note": "Primer plano fuerte para abrir."
    }
  ]
}
```

## ExportResult

```json
{
  "schema_version": "0.1",
  "target": "resolve",
  "status": "success",
  "timeline_name": "AUTO_REEL_2026_05_29",
  "created_at": "2026-05-29T10:30:00+02:00",
  "warnings": []
}
```

## Reglas de compatibilidad

- Todo contrato debe tener `schema_version`.
- Los paths deben poder normalizarse, pero no deben perder el path original elegido por el usuario.
- Los tiempos se guardan en segundos; los exportadores convierten a frames.
- Las decisiones deben incluir razon y confianza para ser auditables.
- Las alternativas deben guardarse para regeneracion parcial rapida.
