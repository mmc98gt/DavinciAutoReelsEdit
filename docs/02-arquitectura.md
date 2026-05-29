# Arquitectura

## Resumen

AutoReelGen se divide en cuatro capas:

1. Interfaz local: configuracion, revision, preview, cola de trabajos y control de Resolve.
2. Orquestador: jobs, estado, cache, perfiles, proveedores y contratos.
3. Motor de analisis y planificacion: audio, vision, embeddings, scoring y montaje.
4. Exportadores: DaVinci Resolve API, FCPXML, OTIO y JSON.

## Flujo principal

```text
UI
  -> Proyecto y configuracion
  -> Ingesta de medios
  -> Analisis de audio
  -> Analisis de brutos
  -> Indices semanticos y cache
  -> Planificador de montaje
  -> Vista previa y ajustes manuales
  -> Exportador Resolve/FCPXML/OTIO
```

## Modulos propuestos

```text
app/
  ui/                Interfaz y estado visible.
  orchestrator/      Jobs, perfiles, configuracion y eventos.
  project/           Proyecto, rutas, presets y persistencia.
  ingest/            Escaneo, metadatos, proxies y validacion de medios.
  audio/             Transcripcion, segmentacion, diarizacion y beat detection.
  vision/            Scene detection, keyframes, captions, calidad y embeddings.
  models/            Registro de proveedores locales/cloud/hibridos.
  matching/          Busqueda semantica, scoring, diversidad y reranking.
  planner/           Generacion de timeline y alternativas.
  preview/           Timeline previa, miniaturas y edicion manual.
  exporters/         Resolve, FCPXML, OTIO y JSON.
  storage/           SQLite, cache, indices vectoriales y artefactos.
  diagnostics/       Logs, reportes, health checks y metricas.
```

Esta estructura es una guia documental, no una implementacion inicial.

## Separacion de responsabilidades

- UI: no decide montaje; solo configura, muestra y permite ajustes.
- Orquestador: sabe que trabajo ejecutar, con que configuracion y en que orden.
- Model registry: resuelve proveedores y modelos disponibles en tiempo de ejecucion.
- Analisis: produce hechos sobre medios, no decisiones finales de edicion.
- Planner: convierte segmentos y candidatos en una timeline razonada.
- Exporters: traducen la timeline abstracta al destino elegido.

## Pipeline de datos

- `ProjectConfig`: preferencias, rutas, modelos, formato, estilo y Resolve.
- `MediaInventory`: archivos detectados y estado de analisis.
- `AudioAnalysis`: transcripcion, segmentos y beats.
- `VisualAnalysis`: escenas, captions, tags, scores y embeddings.
- `CandidateSet`: escenas candidatas por segmento.
- `EditDecisionPlan`: timeline abstracta con razones y confianza.
- `ExportResult`: resultado de envio a Resolve o archivo exportado.

## Persistencia

- SQLite para proyectos, jobs, configuracion y metadatos.
- Carpeta de cache para miniaturas, keyframes y artefactos pesados.
- Indice vectorial local para embeddings.
- JSON exportable para decisiones de edicion y depuracion.

## Extension de proveedores

Cada tarea de IA debe declarar una capacidad, no un proveedor fijo:

- `transcription`
- `diarization`
- `text_embedding`
- `image_embedding`
- `video_captioning`
- `reranking`
- `creative_planning`

La UI debe permitir cambiar la implementacion de cada capacidad.

## Modos de ejecucion

- Local: todos los modelos y datos permanecen en la maquina.
- Cloud: se usan APIs externas para mejorar calidad o velocidad.
- Hibrido: analisis base local y reranking/captions complejos en cloud.
- Manual asistido: el usuario puede bloquear decisiones y pedir regeneracion parcial.
