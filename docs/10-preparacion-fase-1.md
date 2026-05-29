# Preparacion de Fase 1

Este documento cierra las decisiones minimas necesarias para iniciar la Fase 1 sin empezar aun la implementacion.

## Estado

Preparacion completada. La Fase 1 puede iniciarse en un turno posterior cuando el usuario lo pida explicitamente.

## Decisiones cerradas

### Nombre del proyecto

Decision: mantener `AutoReelGen` como nombre interno del producto y usar `DavinciAutoReelsEdit` como nombre del repositorio GitHub.

Motivo:

- `AutoReelGen` describe mejor el producto completo, que no debe quedar limitado a Resolve.
- `DavinciAutoReelsEdit` encaja como nombre de repositorio orientado al destino inicial.
- Si en el futuro se decide un nombre comercial, se cambiara en una fase de producto, no antes del MVP.

### Stack inicial

Decision: iniciar Fase 1 con Python 3.12, backend local FastAPI, UI web local servida por la app y frontend React + TypeScript cuando se implemente la interfaz.

Motivo:

- Python encaja con FFmpeg, PySceneDetect, Whisper/faster-whisper, OpenCV, FAISS y scripting de Resolve.
- FastAPI permite separar orquestacion, jobs, contratos y proveedores.
- React + TypeScript permite una UI rica para configuracion, preview, jobs y controles avanzados.
- El arranque final debe empaquetarse como aplicacion sin parametros; durante desarrollo puede existir servidor local interno.

Decision operativa para MVP:

- No crear una CLI como interfaz principal.
- Permitir comandos de desarrollo solo como soporte interno.
- Mantener backend y UI desacoplados por contratos.

### Persistencia inicial

Decision: usar SQLite para proyectos, jobs, configuracion y metadatos; usar carpeta de cache para miniaturas, keyframes e indices; usar JSON para contratos exportables.

Motivo:

- SQLite es suficiente para una app local.
- Facilita inspeccion y portabilidad.
- Evita introducir infraestructura externa en el MVP.

### Vector search inicial

Decision: usar FAISS local como primera opcion de indice vectorial.

Motivo:

- Encaja con local-first.
- Es rapido y ampliamente usado.
- No obliga a levantar un servicio externo.

Decision aplazada:

- Evaluar Qdrant local en Fase 3 si se necesita gestion avanzada de colecciones, filtros o persistencia vectorial mas rica.

### Exportacion inicial

Decision: el primer entregable debe generar siempre `EditDecisionPlan` en JSON. La integracion con Resolve API sera la salida prioritaria si el entorno lo permite; FCPXML/OTIO quedan como fallback documentado.

Motivo:

- JSON permite depurar sin Resolve.
- Resolve API cumple el objetivo del producto.
- FCPXML/OTIO evitan bloquear el MVP si la API de Resolve da problemas.

### Modelo local inicial

Decision: definir proveedores por capacidad y empezar con opciones locales pequenas o medianas:

- Transcripcion: faster-whisper como primera opcion.
- Deteccion de escenas: PySceneDetect.
- Procesado multimedia: FFmpeg/ffprobe.
- Embeddings: Sentence Transformers para texto y OpenCLIP para imagen cuando se implemente matching visual.
- Captions visuales: dejar interfaz preparada; modelo concreto se validara durante Fase 1/Fase 2 segun hardware.

Motivo:

- Permite MVP local sin depender de APIs.
- Evita bloquear la arquitectura por un modelo VLM pesado desde el dia uno.

### Preview inicial

Decision: el primer preview debe ser funcional y auditable, no una timeline visual completa.

Debe mostrar:

- Segmento de audio.
- Clip elegido.
- Inicio/fin fuente.
- Inicio/fin timeline.
- Miniatura si existe.
- Razon de seleccion.
- Confianza.
- Alternativas si el planner ya las produce.

Motivo:

- Permite revisar decisiones antes de Resolve.
- Reduce alcance visual del MVP.

### Rama principal

Decision: mantener `master` como rama principal mientras el remoto ya la sigue.

Motivo:

- El repositorio ya esta inicializado y subido como `master`.
- Cambiar a `main` no aporta valor antes del MVP.

Decision aplazada:

- Renombrar a `main` solo si se decide estandarizar el repo antes de abrir colaboracion externa.

### Convencion de commits

Decision: usar commits imperativos cortos en ingles, con prefijos cuando ayuden.

Ejemplos:

- `docs: complete phase 0 planning`
- `feat: add project configuration model`
- `test: cover edit decision contract`
- `fix: handle missing media metadata`

Motivo:

- Mantiene historial legible.
- Encaja con herramientas futuras de changelog si se adoptan.

## Estructura prevista para Fase 1

No se crea todavia. Cuando empiece Fase 1, la estructura inicial debera seguir esta forma:

```text
app/
  backend/
    api/
    orchestrator/
    project/
    ingest/
    audio/
    vision/
    models/
    matching/
    planner/
    exporters/
    storage/
    diagnostics/
  frontend/
    src/
      app/
      components/
      features/
      settings/
      timeline/
      jobs/
      providers/
tests/
  contracts/
  planner/
  providers/
  exporters/
```

Reglas:

- No mezclar UI con logica de planificacion.
- No poner proveedores concretos dentro del planner.
- No acoplar exportadores a contratos internos mutables.
- No crear carpetas vacias sin uso inmediato cuando empiece la implementacion.

## Tests de aceptacion preparados para Fase 1

Estos tests se deben convertir en pruebas automatizadas durante Fase 1:

- La app puede arrancar sin parametros obligatorios.
- Un proyecto minimo puede guardarse y reabrirse.
- `ProjectConfig` valida rutas y configuracion basica.
- `AudioAnalysis` contiene segmentos con tiempos coherentes.
- `VisualAnalysis` contiene escenas con rangos validos.
- `EditDecisionPlan` no tiene rangos fuera de duracion.
- La conversion segundos/frames es estable.
- El planner puede funcionar con proveedores falsos.
- Un fallo de Resolve no impide exportar JSON.
- El modo local-only no permite llamadas cloud.

## Criterios de entrada para Fase 1

- Fase 0 marcada como completada.
- Skill local validada.
- Decisiones abiertas criticas cerradas o aplazadas.
- Usuario pide explicitamente empezar implementacion.
- No hay codigo de producto previo que condicione la estructura.

## Decisiones aplazadas no bloqueantes

- Modelo VLM local definitivo para captions avanzados.
- Qdrant frente a FAISS en fases posteriores.
- Renombrar rama `master` a `main`.
- Instalador final de escritorio.
- Soporte macOS/Linux.
