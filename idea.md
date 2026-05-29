## Veredicto

Sí, es posible construirlo, pero no como “un plugin mágico de Resolve que entienda vídeos por sí solo”. La arquitectura realista es esta:

**Un asistente externo analiza audio y vídeo, genera una lista de decisiones de edición, y un script de DaVinci Resolve importa los medios y construye la timeline automáticamente.**

DaVinci Resolve permite scripting con Python/Lua, importar medios, crear timelines, añadir pistas, colocar rangos concretos de clips con `startFrame`, `endFrame`, `trackIndex` y `recordFrame`, insertar títulos/generadores, crear subtítulos desde audio y exportar/importar timelines en formatos como FCPXML, OTIO, EDL, AAF y DRT. ([Gist][1])

La parte más difícil no es conectar con Resolve. La parte difícil es decidir **qué fragmento de qué clip encaja semánticamente con cada frase del audio**.

---

# 1. Qué se puede automatizar en DaVinci Resolve

La API de Resolve permite:

* Importar archivos o carpetas al Media Pool con `ImportMedia`.
* Crear una timeline vacía con `CreateEmptyTimeline`.
* Añadir pistas de vídeo/audio con `AddTrack`.
* Añadir clips a la timeline con `AppendToTimeline`.
* Pasar rangos exactos de fuente mediante `startFrame` y `endFrame`.
* Colocar clips en una posición concreta de timeline con `recordFrame`.
* Seleccionar pista mediante `trackIndex`.
* Usar `mediaType` para insertar solo vídeo o solo audio.
* Importar timelines desde FCPXML, OTIO, EDL, AAF, XML o DRT con `ImportTimelineFromFile`. ([Gist][1])

La documentación pública más actualizada que he encontrado refleja la API de Resolve 20.3 y fue actualizada el 7 de octubre de 2025; además indica que los scripts pueden ejecutarse desde la consola, desde el menú de scripts o desde línea de comandos, y que Resolve debe estar abierto para que un script externo conecte. ([Gist][1])

DaVinci Resolve 21 ya aparece en fuentes oficiales de Blackmagic como versión pública/beta de 2026, y Studio sigue siendo la opción recomendable para automatización seria porque incluye Neural Engine, más funciones AI, aceleración avanzada y workflow integration plug-ins. ([Blackmagic Design][2])

---

# 2. Diseño del producto

Yo lo diseñaría como una aplicación llamada, por ejemplo:

**Resolve AutoCut Assistant**

Con tres capas:

```text
┌──────────────────────────────────────────┐
│ UI / Botón                               │
│ - Seleccionar carpeta de brutos          │
│ - Seleccionar audio principal            │
│ - Estilo: reel, vlog, deportivo, etc.    │
│ - Botón: Analizar / Crear timeline       │
└──────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────┐
│ Motor de análisis IA                     │
│ - Transcripción del audio principal      │
│ - Segmentación por frases                │
│ - Análisis visual de clips               │
│ - Búsqueda semántica                     │
│ - Scoring de momentos interesantes       │
│ - Generación de decisiones de edición    │
└──────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────┐
│ Integración con DaVinci Resolve          │
│ - Importar medios                        │
│ - Crear timeline                         │
│ - Colocar voiceover en A1                │
│ - Insertar clips en V1/V2                │
│ - Añadir marcadores/subtítulos opcionales│
└──────────────────────────────────────────┘
```

La UI puede ser una app local con **Tauri**, **Electron**, **PySide6** o incluso una interfaz web local con **FastAPI + React**. Para un MVP técnico, usaría **PySide6** o **FastAPI + una web local**, porque el motor principal probablemente será Python.

---

# 3. Pipeline recomendado

## Entrada

Ejemplo:

```text
/proyecto_reel/
  /brutos/
    clip_001.mp4
    clip_002.mp4
    clip_003.mov
  /audio/
    voz_final.wav
  config.yaml
```

`config.yaml`:

```yaml
project_name: "Reel gimnasio disciplina"
timeline_fps: 30
format: "vertical_1080x1920"
duration_seconds: 30

style:
  pacing: "fast"
  min_shot_duration: 0.7
  max_shot_duration: 2.5
  avoid_repeated_clip: true
  prefer_faces: true
  prefer_motion: true
  allow_slow_motion: true

semantic:
  mode: "hybrid"
  local_first: true
  cloud_fallback: true
```

---

# 4. Cómo decidir qué clips usar

La IA debería trabajar en tres niveles.

## Nivel 1: audio principal

El audio de voz es la columna vertebral. Primero se transcribe con timestamps.

Opciones:

### Cloud

OpenAI permite transcripción con `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` y `gpt-4o-transcribe-diarize`; la API soporta formatos como `mp3`, `mp4`, `m4a`, `wav` y `webm`, aunque los uploads de archivo están limitados a 25 MB y para archivos largos conviene trocear sin cortar a mitad de frase. ([OpenAI Developers][3])

### Local

* `faster-whisper`
* `WhisperX`
* `whisper.cpp`
* `pyannote.audio` si necesitas diarización

WhisperX es especialmente útil porque añade timestamps a nivel palabra usando VAD y forced alignment, lo que encaja muy bien con edición automática. ([GitHub][4])

Salida esperada:

```json
{
  "audio": "voz_final.wav",
  "duration": 30.0,
  "segments": [
    {
      "id": 1,
      "start": 0.0,
      "end": 3.2,
      "text": "La disciplina no aparece cuando tienes ganas.",
      "keywords": ["disciplina", "constancia", "esfuerzo"],
      "visual_intent": "persona entrenando con esfuerzo, rutina, concentración"
    },
    {
      "id": 2,
      "start": 3.2,
      "end": 6.5,
      "text": "Aparece cuando repites incluso cansado.",
      "keywords": ["repetición", "cansancio", "entrenamiento"],
      "visual_intent": "repeticiones de ejercicio, sudor, fatiga, levantamiento"
    }
  ]
}
```

---

## Nivel 2: análisis de brutos

Para cada vídeo bruto:

1. Extraer metadatos con `ffprobe`.
2. Detectar cortes naturales con PySceneDetect.
3. Extraer keyframes por escena.
4. Extraer audio del clip si tiene diálogo o sonido útil.
5. Generar embeddings visuales.
6. Generar captions visuales.
7. Calcular calidad técnica: nitidez, movimiento, exposición, caras, encuadre.
8. Guardar todo en SQLite/Parquet + FAISS.

PySceneDetect está pensado precisamente para detectar cambios de plano y puede dividir vídeos en clips o exportar timecodes utilizables en otras herramientas. ([SceneDetect][5])

Para embeddings y búsqueda semántica:

* **OpenCLIP** para imagen/texto local.
* **ImageBind** para imagen, vídeo, texto y audio en un espacio común.
* **Sentence Transformers** para texto.
* **FAISS** para búsqueda vectorial local rápida.

OpenCLIP es una implementación open source de CLIP entrenada con distintos datasets; ImageBind alinea modalidades como imagen/vídeo, texto y audio en un espacio compartido; FAISS sirve para búsqueda eficiente sobre vectores densos. ([GitHub][6])

Salida esperada:

```json
{
  "clip_id": "clip_002",
  "file": "/brutos/clip_002.mp4",
  "scenes": [
    {
      "scene_id": "clip_002_s003",
      "start": 12.4,
      "end": 16.1,
      "duration": 3.7,
      "caption": "Hombre haciendo press banca con esfuerzo, plano cerrado, ambiente de gimnasio.",
      "tags": ["gimnasio", "press banca", "esfuerzo", "pesas", "sudor"],
      "quality_score": 0.82,
      "motion_score": 0.76,
      "face_score": 0.41,
      "embedding_id": "vec_839201"
    }
  ]
}
```

---

## Nivel 3: matching semántico

Por cada frase del audio principal, el sistema busca escenas que encajen.

Scoring recomendado:

```text
score_total =
  0.40 * similitud_texto_visual
+ 0.20 * similitud_keywords_tags
+ 0.15 * calidad_técnica
+ 0.10 * movimiento
+ 0.10 * diversidad respecto al clip anterior
+ 0.05 * ajuste de duración
```

Para reels, además añadiría reglas de montaje:

```text
- Primer clip muy fuerte visualmente.
- Evitar repetir el mismo bruto dos veces seguidas.
- Cortes cada 0.7 - 2.5 s.
- Mantener el audio intacto.
- Priorizar caras/manos/acción si el estilo es motivacional.
- Usar B-roll abstracto si la frase es conceptual.
- Sincronizar cortes con pausas, palabras clave o golpes de música.
```

Si el audio incluye música, `librosa` puede detectar beats mediante onset strength, tempo estimation y selección de picos compatibles con el tempo, lo cual sirve para ajustar cortes al ritmo. ([Librosa][7])

---

# 5. Modelos recomendados

## Opción A — Local-first

La usaría para privacidad y costes bajos.

```text
Transcripción:
- faster-whisper o WhisperX

Segmentación:
- spaCy / nltk / LLM local

Visión:
- OpenCLIP para embeddings visuales
- Qwen2.5-VL-7B-Instruct para captions de frames o escenas
- Opcional: Qwen2.5-Omni / Qwen3-Omni si quieres audio + vídeo

Vector search:
- FAISS

Procesado vídeo:
- FFmpeg
- PySceneDetect
- OpenCV

App:
- Python + FastAPI
- PySide6 o Tauri/React
- SQLite + Parquet
```

Qwen2.5-VL está diseñado para comprensión de imagen y vídeo, con dynamic FPS sampling y capacidad de localizar eventos en el tiempo; existe en tamaños 3B, 7B y 72B. ([Hugging Face][8])

Ventajas:

* Coste por reel casi cero.
* Privacidad.
* Funciona offline.
* Muy bueno para flujos repetitivos.

Desventajas:

* Necesitas GPU decente.
* La comprensión semántica visual puede ser inferior a modelos cloud.
* Montaje “creativo” necesitará mucha iteración.

---

## Opción B — Cloud-first

La usaría si quieres máxima calidad pronto.

```text
Transcripción:
- OpenAI gpt-4o-transcribe
- OpenAI gpt-4o-transcribe-diarize si hay varios hablantes

Visión / vídeo:
- Gemini API para vídeo largo
- OpenAI vision sobre keyframes seleccionados
- Modelos multimodales para captions densos

Texto / planificación:
- GPT-5.5 / GPT-4.1 / Claude / Gemini
- Embeddings OpenAI o Voyage/Cohere

Vector DB:
- FAISS local o Qdrant
```

Gemini puede procesar vídeo directamente; su documentación indica que los modelos con ventana de 1M tokens pueden tratar hasta 1 hora de vídeo a resolución por defecto o 3 horas a baja resolución, con muestreo por defecto de 1 FPS y timestamps por segundo. ([Google AI for Developers][9])

OpenAI también ofrece visión sobre imágenes mediante sus modelos multimodales, útil para analizar keyframes seleccionados en lugar de subir vídeos completos. ([OpenAI Developers][10])

Ventajas:

* Mucho mejor razonamiento semántico.
* Menos ingeniería ML inicial.
* Mejor para captions visuales complejos.

Desventajas:

* Coste variable.
* Latencia.
* Privacidad.
* Dependencia de API externa.

---

## Opción C — Híbrida recomendada

Esta es la que implementaría.

```text
Local:
- FFmpeg
- PySceneDetect
- WhisperX/faster-whisper
- OpenCLIP/ImageBind
- FAISS
- SQLite

Cloud solo cuando haga falta:
- Captions visuales complejos
- Re-ranking final
- Interpretación creativa del guion
- Validación de montaje
```

Así consigues que el 80% del trabajo sea barato/local y usas modelos grandes para las decisiones donde más aportan.

---

# 6. Formato de decisión de edición

El motor IA debería generar un JSON intermedio. Esto es clave porque te permite depurar sin abrir Resolve.

```json
{
  "timeline": {
    "name": "AUTO_REEL_2026_05_29",
    "fps": 30,
    "resolution": "1080x1920",
    "duration_frames": 900
  },
  "audio_main": {
    "file": "/proyecto/audio/voz_final.wav",
    "track": 1,
    "record_frame": 0
  },
  "video_edits": [
    {
      "source_file": "/proyecto/brutos/clip_002.mp4",
      "source_in_sec": 12.4,
      "source_out_sec": 14.1,
      "record_in_sec": 0.0,
      "record_out_sec": 1.7,
      "track": 1,
      "reason": "Coincide con 'disciplina' y muestra esfuerzo físico claro.",
      "confidence": 0.86
    },
    {
      "source_file": "/proyecto/brutos/clip_007.mp4",
      "source_in_sec": 3.8,
      "source_out_sec": 6.4,
      "record_in_sec": 1.7,
      "record_out_sec": 4.3,
      "track": 1,
      "reason": "Repetición de ejercicio sincronizada con frase sobre constancia.",
      "confidence": 0.79
    }
  ],
  "markers": [
    {
      "frame": 0,
      "color": "Green",
      "name": "Hook",
      "note": "Primer plano fuerte"
    }
  ]
}
```

Este JSON es el contrato entre la IA y Resolve.

---

# 7. Inserción en DaVinci Resolve

Código base conceptual:

```python
from pathlib import Path
import json
import DaVinciResolveScript as dvr_script


def sec_to_frame(seconds: float, fps: int) -> int:
    return int(round(seconds * fps))


def require(value, message: str):
    if not value:
        raise RuntimeError(message)
    return value


def connect_resolve():
    resolve = dvr_script.scriptapp("Resolve")
    require(resolve, "DaVinci Resolve no está abierto o la API no está disponible.")
    project_manager = require(resolve.GetProjectManager(), "No se pudo obtener ProjectManager.")
    project = require(project_manager.GetCurrentProject(), "No hay proyecto activo.")
    media_pool = require(project.GetMediaPool(), "No se pudo obtener MediaPool.")
    return resolve, project, media_pool


def import_media(media_pool, paths):
    imported = media_pool.ImportMedia([str(p) for p in paths])
    require(imported, "No se importaron medios.")
    return imported


def build_file_index(media_items):
    index = {}

    for item in media_items:
        props = item.GetClipProperty()
        file_path = props.get("File Path") or props.get("FilePath") or props.get("Clip Path")

        if file_path:
            index[str(Path(file_path).resolve())] = item

    return index


def create_timeline(project, media_pool, name: str):
    timeline = media_pool.CreateEmptyTimeline(name)
    require(timeline, f"No se pudo crear la timeline: {name}")
    project.SetCurrentTimeline(timeline)
    return timeline


def ensure_tracks(timeline, video_tracks=1, audio_tracks=1):
    while timeline.GetTrackCount("video") < video_tracks:
        require(timeline.AddTrack("video"), "No se pudo añadir pista de vídeo.")

    while timeline.GetTrackCount("audio") < audio_tracks:
        require(timeline.AddTrack("audio", "stereo"), "No se pudo añadir pista de audio.")


def append_video_edits(media_pool, file_index, edits, fps):
    clip_infos = []

    for edit in edits:
        source_path = str(Path(edit["source_file"]).resolve())
        item = require(file_index.get(source_path), f"Clip no encontrado en MediaPool: {source_path}")

        clip_infos.append({
            "mediaPoolItem": item,
            "startFrame": sec_to_frame(edit["source_in_sec"], fps),
            "endFrame": sec_to_frame(edit["source_out_sec"], fps),
            "recordFrame": sec_to_frame(edit["record_in_sec"], fps),
            "trackIndex": int(edit.get("track", 1)),
            "mediaType": 1  # Solo vídeo
        })

    result = media_pool.AppendToTimeline(clip_infos)
    require(result, "AppendToTimeline falló al insertar clips de vídeo.")
    return result


def main(decision_json_path: str):
    data = json.loads(Path(decision_json_path).read_text(encoding="utf-8"))

    fps = int(data["timeline"]["fps"])
    video_files = {Path(e["source_file"]).resolve() for e in data["video_edits"]}
    audio_file = Path(data["audio_main"]["file"]).resolve()
    all_files = list(video_files | {audio_file})

    resolve, project, media_pool = connect_resolve()

    imported_items = import_media(media_pool, all_files)
    file_index = build_file_index(imported_items)

    timeline = create_timeline(project, media_pool, data["timeline"]["name"])
    ensure_tracks(timeline, video_tracks=2, audio_tracks=2)

    # Insertar voz principal.
    audio_item = require(file_index.get(str(audio_file)), f"Audio no encontrado: {audio_file}")
    audio_duration_frames = sec_to_frame(data["timeline"]["duration_frames"] / fps, fps)

    media_pool.AppendToTimeline([{
        "mediaPoolItem": audio_item,
        "startFrame": 0,
        "endFrame": audio_duration_frames,
        "recordFrame": int(data["audio_main"].get("record_frame", 0)),
        "trackIndex": int(data["audio_main"].get("track", 1)),
        "mediaType": 2  # Solo audio
    }])

    append_video_edits(media_pool, file_index, data["video_edits"], fps)

    resolve.OpenPage("edit")


if __name__ == "__main__":
    main("edit_decisions.json")
```

El método crítico aquí es `AppendToTimeline([{clipInfo}, ...])`, que acepta `mediaPoolItem`, `startFrame`, `endFrame`, `mediaType`, `trackIndex` y `recordFrame`. ([Gist][1])

---

# 8. Cómo hacer el “botón”

Tienes tres opciones realistas.

## Opción 1: app externa con botón “Enviar a Resolve”

La más limpia.

```text
App local → genera edit_decisions.json → llama script de Resolve → crea timeline
```

Ventajas:

* UI moderna.
* Logs, previews, configuración.
* No dependes tanto de limitaciones de UI interna de Resolve.

## Opción 2: script en Workspace > Scripts

DaVinci Resolve escanea carpetas de scripts y permite lanzarlos desde el menú de la aplicación; la documentación indica rutas de instalación para Windows, macOS y Linux. ([Gist][1])

Esto no es exactamente un botón visual grande, pero sí un comando integrado dentro de Resolve.

## Opción 3: Workflow Integration Plugin

DaVinci Resolve Studio soporta workflow integration plug-ins y JavaScript APIs para integraciones con gestores de assets, automatización y sistemas externos. ([Blackmagic Design][11])

Es la opción más “producto profesional”, pero también la más costosa de implementar.

Mi recomendación:

```text
MVP: app externa + script Python
Producto v1: app externa con watch folder
Producto v2: workflow integration plugin dentro de Resolve Studio
```

---

# 9. Plan de implementación realista

## Fase 1 — MVP funcional

Objetivo: dado un audio de 30 segundos y 10 clips, crear una timeline automática simple.

Implementar:

* Selector de carpeta.
* Selector de audio.
* Transcripción del audio.
* Segmentación por frases.
* Detección de escenas con PySceneDetect.
* Extracción de keyframes.
* Caption simple por escena.
* Matching semántico básico.
* JSON de decisiones.
* Script que crea timeline en Resolve.

Resultado esperado:

```text
Audio en A1.
Clips en V1.
Cortes alineados aproximadamente con frases.
Timeline editable manualmente.
```

## Fase 2 — Calidad de montaje

Añadir:

* Scoring visual.
* Detección de caras.
* Detección de movimiento.
* Evitar clips repetidos.
* Re-ranking con LLM.
* Cortes por ritmo.
* Ajuste vertical 9:16.
* Marcadores explicando por qué se eligió cada clip.
* Preview HTML antes de importar a Resolve.

## Fase 3 — Producto usable

Añadir:

* Watch folder.
* Cola de trabajos.
* Perfiles de estilo: “reel motivacional”, “tutorial”, “vlog”, “producto”, “deporte”.
* Caché de análisis por clip.
* Miniaturas de escenas.
* Botón “Regenerar montaje”.
* Control manual: bloquear clip, reemplazar clip, cambiar ritmo.
* Exportación directa desde Resolve opcional.

## Fase 4 — Asistente avanzado

Añadir:

* Feedback loop: “más épico”, “menos cortes”, “más planos de cara”.
* Edición por comandos naturales.
* Subtítulos automáticos.
* Títulos Text+.
* B-roll inteligente por conceptos abstractos.
* Adaptación a formatos: TikTok, Reels, YouTube Shorts, horizontal.
* Plantillas Fusion.

---

# 10. Limitaciones importantes

## 1. El montaje no será perfecto desde el día uno

La similitud semántica entre una frase y una imagen no siempre es obvia. Por ejemplo:

```text
Frase: "No abandones cuando nadie te ve."
```

Visualmente podría encajar con:

* persona entrenando sola,
* amanecer,
* zapatillas corriendo,
* manos preparando material,
* plano oscuro de concentración.

Esto exige interpretación creativa, no solo búsqueda literal.

## 2. Los modelos locales pueden quedarse cortos

OpenCLIP encuentra relación imagen-texto, pero no siempre entiende narrativa. Para mejor calidad, conviene usar captions de modelos VLM como Qwen2.5-VL, Qwen3-Omni, Gemini o OpenAI vision.

## 3. La API de Resolve no sustituye al editor humano

Sirve para montar una primera versión editable. El objetivo realista es ahorrar el 60-80% del trabajo bruto, no generar siempre una pieza final perfecta.

## 4. Hay que cachear todo

Analizar vídeo es caro. Cada clip debería procesarse una vez y guardarse:

```text
clip → escenas → keyframes → embeddings → captions → scores
```

Si cambias el audio, reutilizas el análisis visual.

## 5. Resolve debe estar abierto para scripting externo

La documentación indica que Resolve debe estar ejecutándose para que un script externo pueda invocarse, aunque también existe modo headless `-nogui` con APIs disponibles. ([Gist][1])

---

# 11. Stack tecnológico recomendado

Mi stack final sería:

```text
Lenguaje principal:
- Python 3.11 / 3.12

Procesado multimedia:
- FFmpeg
- ffmpeg-python
- PySceneDetect
- OpenCV
- librosa

ASR:
- WhisperX local
- fallback cloud: OpenAI gpt-4o-transcribe

Visión:
- OpenCLIP local
- Qwen2.5-VL-7B para captions locales
- fallback cloud: Gemini video / OpenAI vision

Embeddings:
- Sentence Transformers para texto local
- OpenAI embeddings si usas cloud
- FAISS para búsqueda vectorial

Persistencia:
- SQLite para proyectos
- Parquet para features
- FAISS index para vectores
- JSON para edit decisions

Backend:
- FastAPI

UI:
- PySide6 para MVP rápido
- Tauri + React para producto pulido

Resolve:
- Python scripting API
- ImportMedia
- CreateEmptyTimeline
- AddTrack
- AppendToTimeline
- Opcional: ImportTimelineFromFile con FCPXML/OTIO
```

OpenTimelineIO también es buena pieza si quieres generar timelines de forma independiente al NLE y luego importar/exportar; OTIO es una API y formato de intercambio editorial que referencia medios externos y soporta clips, timing, tracks, transiciones, markers y metadata. ([OpenTimelineIO][12])

---

# 12. Arquitectura interna recomendada

```text
src/
  autocut/
    ingest/
      scanner.py
      ffprobe.py
      proxy.py

    audio/
      transcribe.py
      segment_voiceover.py
      beat_detect.py

    vision/
      scene_detect.py
      keyframes.py
      captions.py
      embeddings.py
      quality.py

    matching/
      query_builder.py
      scorer.py
      planner.py
      diversity.py

    resolve/
      connect.py
      import_media.py
      build_timeline.py
      markers.py

    storage/
      db.py
      faiss_index.py
      cache.py

    ui/
      app.py

    schemas/
      edit_decision.py
      project_config.py
```

La pieza más importante es `planner.py`, porque decide el montaje.

Pseudoalgoritmo:

```python
def plan_edit(voice_segments, candidate_scenes, target_duration):
    timeline = []
    used_sources = set()

    for segment in voice_segments:
        query = build_visual_query(segment)

        candidates = retrieve_similar_scenes(
            query=query,
            scenes=candidate_scenes,
            top_k=30
        )

        ranked = rerank_candidates(
            voice_segment=segment,
            candidates=candidates,
            used_sources=used_sources
        )

        selected = choose_best_fit(
            ranked=ranked,
            target_duration=segment.end - segment.start
        )

        timeline.append({
            "source_file": selected.file,
            "source_in_sec": selected.best_start,
            "source_out_sec": selected.best_end,
            "record_in_sec": segment.start,
            "record_out_sec": segment.end,
            "reason": selected.reason,
            "confidence": selected.score
        })

        used_sources.add(selected.file)

    return timeline
```

---

# 13. Mi recomendación práctica

Construiría esto en este orden:

1. **MVP local** con WhisperX, PySceneDetect, OpenCLIP, FAISS y script Resolve.
2. Añadir **captions visuales con Qwen2.5-VL** para mejorar matching.
3. Añadir **reranking con API externa** solo para las mejores 20-30 escenas candidatas.
4. Añadir UI con botón “Crear timeline en Resolve”.
5. Añadir watch folder.
6. Añadir perfiles de estilo.

La primera versión no debería intentar editar como un humano. Debe hacer esto muy bien:

```text
“Dame un audio de 30 segundos y 10-50 brutos.
Te devuelvo una timeline ordenada, editable y razonablemente alineada con el mensaje.”
```

Eso sí es viable, útil y técnicamente alcanzable.

---

## Conclusión

La idea es viable y tiene sentido como producto. La clave es no depender de DaVinci Resolve para la inteligencia: Resolve debe ser el **motor de ensamblaje**, no el cerebro. El cerebro debe ser un pipeline externo que transforme audio + brutos en un `edit_decisions.json`.

La versión más realista sería:

```text
Carpeta de brutos
+ audio principal
→ análisis local/cloud
→ selección semántica de fragmentos
→ JSON de montaje
→ botón “Enviar a DaVinci”
→ timeline automática en Resolve
```

Para un primer prototipo serio, yo usaría:

```text
Python + FastAPI/PySide6
FFmpeg + PySceneDetect
WhisperX
OpenCLIP + Qwen2.5-VL
FAISS + SQLite
DaVinci Resolve Studio Python API
```

Ese stack permite crear un asistente útil sin esperar a que Resolve incorpore una función nativa equivalente.

[1]: https://gist.github.com/X-Raym/2f2bf453fc481b9cca624d7ca0e19de8 "DaVinci Resolve Scripting API Doc v20.3 · GitHub"
[2]: https://www.blackmagicdesign.com/media/release/20260414-01?utm_source=chatgpt.com "Blackmagic Design Announces DaVinci Resolve 21"
[3]: https://developers.openai.com/api/docs/guides/speech-to-text "Speech to text | OpenAI API"
[4]: https://github.com/m-bain/whisperX?utm_source=chatgpt.com "WhisperX: Automatic Speech Recognition with Word-level ..."
[5]: https://www.scenedetect.com/features/?utm_source=chatgpt.com "Features"
[6]: https://github.com/mlfoundations/open_clip?utm_source=chatgpt.com "mlfoundations/open_clip: An open source implementation ..."
[7]: https://librosa.org/doc/0.11.0/generated/librosa.beat.beat_track.html?utm_source=chatgpt.com "librosa.beat.beat_track — librosa 0.11.0 documentation"
[8]: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct?utm_source=chatgpt.com "Qwen/Qwen2.5-VL-7B-Instruct"
[9]: https://ai.google.dev/gemini-api/docs/video-understanding "Gemini generateContent API  |  Google AI for Developers"
[10]: https://developers.openai.com/api/docs/guides/images-vision "Images and vision | OpenAI API"
[11]: https://www.blackmagicdesign.com/products/davinciresolve/studio?utm_source=chatgpt.com "DaVinci Resolve – Studio"
[12]: https://opentimelineio.readthedocs.io/en/latest/ "Welcome to OpenTimelineIO’s documentation! — OpenTimelineIO 0.19.0.dev1 documentation"
