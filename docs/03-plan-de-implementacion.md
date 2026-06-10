# Plan de Implementacion

El detalle operativo de cada fase vive en `implementación y fases/`. Este documento mantiene el roadmap resumido; los checklists, evidencias y estado vivo se actualizan en los markdown de esa carpeta.

## Fase 0 - Base del proyecto

Objetivo: dejar clara la direccion antes de programar.

Tareas:

- Documentar vision, alcance y restricciones.
- Definir requisitos funcionales y no funcionales.
- Definir arquitectura logica y contratos de datos.
- Definir matriz de configuracion UI.
- Definir estrategia de proveedores de modelos.
- Definir criterios de validacion.
- Crear skill del proyecto para futuras sesiones de trabajo.

Estado esperado: documentacion lista para iniciar implementacion sin ambiguedades grandes.

Estado de cierre: completada documentalmente. Las decisiones de entrada para Fase 1 estan registradas en `docs/10-preparacion-fase-1.md`.

## Fase 1 - MVP local funcional

Objetivo: generar una timeline basica desde UI para un caso corto.

Entregables:

- App arrancable sin parametros.
- Creacion/apertura de proyecto.
- Selectores de brutos y audio.
- Configuracion basica desde UI.
- Ingesta y metadatos.
- Transcripcion local.
- Deteccion de escenas.
- Matching semantico basico.
- Contrato `EditDecisionPlan`.
- Exportacion JSON.
- Envio basico a Resolve o salida FCPXML/OTIO si Resolve no esta disponible.

Tareas principales:

- Disenar layout de app y navegacion.
- Implementar persistencia de proyecto.
- Implementar registro de proveedores.
- Implementar job queue local.
- Implementar analisis de audio.
- Implementar analisis visual minimo.
- Implementar planificador inicial.
- Implementar preview textual/visual de decisiones.
- Implementar exportador inicial.
- Anadir tests de contratos y planificacion.

## Fase 1.5 - UI moderna ligera

Objetivo: mejorar la interfaz del MVP para que se sienta como una herramienta moderna, bonita y guiada, manteniendo instalacion minima.

Entregables:

- Rediseño visual completo.
- Sistema visual local sin dependencia obligatoria de Node/npm.
- Flujo guiado por pasos: Proyecto, Medios, Analisis, Preview y Exportacion.
- Preview de timeline mas visual.
- Estados claros de carga, error, exito y vacio.
- Configuracion simple/avanzada.
- Verificacion visual en navegador integrado.

Tareas principales:

- Decidir stack ligero definitivo.
- Refactorizar frontend actual en componentes mantenibles.
- Mejorar layout, navegacion, formularios y acciones.
- Hacer el preview mas visual y auditable.
- Documentar como correr la UI sin toolchain frontend.

## Fase 2 - Calidad de montaje

Objetivo: mejorar seleccion visual, ritmo y control del usuario.

Entregables:

- Scores de calidad visual.
- Deteccion de movimiento, caras y duracion util.
- Captions visuales mejores.
- Pesos configurables desde UI.
- Alternativas por segmento.
- Bloqueo y reemplazo manual de clips.
- Regeneracion parcial.
- Marcadores con razones en Resolve.

Tareas principales:

- Anadir matriz de scoring configurable.
- Anadir cache robusta por hash de archivo y parametros de modelo.
- Anadir vista de candidatos por segmento.
- Anadir perfiles de estilo.
- Anadir validacion de continuidad y diversidad.
- Anadir deteccion de beats para musica.

## Fase 3 - Producto usable

Objetivo: convertir el MVP en herramienta diaria.

Entregables:

- Watch folder.
- Cola de trabajos.
- Historial de proyectos.
- Perfiles exportables/importables.
- Diagnostico de modelos y Resolve.
- Presets por plataforma.
- Exportacion directa opcional desde Resolve.
- Gestion de errores y reintentos.

Tareas principales:

- Disenar panel de jobs.
- Anadir health checks de proveedores.
- Anadir configuracion avanzada por proyecto y global.
- Anadir reportes de analisis.
- Anadir backup de planes y versiones.
- Optimizar rendimiento con procesamiento incremental.

## Fase 4 - Asistente avanzado

Objetivo: permitir direccion creativa iterativa.

Entregables:

- Instrucciones naturales: "mas rapido", "mas epico", "menos planos repetidos".
- Reranking avanzado local/cloud.
- Subtitulos automaticos.
- Titulos y plantillas basicas.
- B-roll conceptual.
- Plantillas por marca o estilo.

Tareas principales:

- Anadir capa de comandos de edicion.
- Anadir historial de iteraciones.
- Anadir evaluacion automatica de coherencia narrativa.
- Anadir integracion con plantillas visuales.
- Anadir exportadores adicionales.

## Backlog transversal

- Telemetria local opcional.
- Internacionalizacion.
- Soporte macOS/Linux.
- Benchmarks por hardware.
- Seguridad de claves API.
- Documentacion de instalacion.
- Dataset interno de pruebas con medios pequenos.
