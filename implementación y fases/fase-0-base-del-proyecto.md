# Fase 0 - Base del Proyecto

## Objetivo

Dejar clara la direccion del producto antes de escribir codigo: vision, requisitos, arquitectura, configuracion UI, estrategia de modelos, contratos, integracion con Resolve, validacion y proceso de seguimiento.

## Estado

Estado actual: Completado.

La base documental queda cerrada como fuente de verdad para iniciar Fase 1 en un turno posterior. No se ha creado codigo de producto.

## Entregables

- Documentacion principal en `docs/`.
- Carpeta de seguimiento por fases.
- Skill local actualizada para detectar fases y actualizar checklists.
- Lista de decisiones abiertas.
- Criterios de entrada para Fase 1.

## Checklist principal

- [x] Documentar vision y alcance.
- [x] Documentar requisitos funcionales y no funcionales.
- [x] Documentar arquitectura logica.
- [x] Documentar matriz de configuracion UI.
- [x] Documentar estrategia de modelos y proveedores.
- [x] Documentar contratos de datos.
- [x] Documentar integracion con Resolve.
- [x] Documentar validacion y calidad.
- [x] Documentar riesgos y decisiones abiertas.
- [x] Crear ADR inicial.
- [x] Crear skill local del proyecto.
- [x] Crear carpeta de implementacion y fases.
- [x] Revisar y aprobar decisiones abiertas.
- [x] Definir stack inicial de Fase 1.
- [x] Definir estructura inicial del repositorio para codigo futuro.
- [x] Definir convencion de ramas y commits.

## Tareas detalladas

### 0.1 Vision y alcance

Checklist:

- [x] Describir usuario objetivo.
- [x] Describir propuesta de valor.
- [x] Separar alcance inicial de fuera de alcance.
- [x] Fijar principios: UI primero, local-first, proveedor intercambiable y contratos explicitos.
- [x] Revisar si el nombre AutoReelGen sera definitivo.

Criterio de aceptacion:

- Cualquier agente puede leer `docs/00-vision-y-alcance.md` y entender que producto se quiere construir y que no debe construir todavia.

Decision:

- `AutoReelGen` queda como nombre interno del producto.
- `DavinciAutoReelsEdit` queda como nombre del repositorio GitHub.
- Un nombre comercial futuro queda aplazado y no bloquea Fase 1.

### 0.2 Requisitos

Checklist:

- [x] Definir entrada de proyecto y medios.
- [x] Definir requisitos de analisis de audio y video.
- [x] Definir requisitos de planificacion de montaje.
- [x] Definir requisitos de UI.
- [x] Definir requisitos de Resolve y salida.
- [x] Definir restricciones no negociables.
- [x] Convertir requisitos criticos en tests de aceptacion cuando empiece codigo.

Criterio de aceptacion:

- Los requisitos impiden crear una herramienta CLI-only o dependiente de un unico proveedor.

Tests de aceptacion preparados:

- La app arranca sin parametros obligatorios.
- Un proyecto minimo se guarda y reabre.
- `ProjectConfig`, `AudioAnalysis`, `VisualAnalysis` y `EditDecisionPlan` validan coherencia basica.
- El planner funciona con proveedores falsos.
- Un fallo de Resolve no impide exportar JSON.
- El modo local-only bloquea llamadas cloud.

Referencia: `docs/10-preparacion-fase-1.md`.

### 0.3 Arquitectura

Checklist:

- [x] Separar UI, orquestador, analisis, planner, almacenamiento y exportadores.
- [x] Definir capacidades de proveedores de IA.
- [x] Definir flujo principal.
- [x] Definir persistencia esperada.
- [x] Elegir stack concreto de UI y backend.
- [x] Definir estructura real de paquetes al iniciar Fase 1.

Criterio de aceptacion:

- La arquitectura permite cambiar modelos y exportadores sin reescribir el planner.

Decisiones:

- Motor local en Python 3.12.
- Backend local con FastAPI.
- UI con React + TypeScript cuando empiece la implementacion.
- SQLite para proyectos/jobs/configuracion.
- Cache local en filesystem.
- FAISS como indice vectorial inicial.
- JSON obligatorio como contrato exportable.
- Resolve API prioritaria, FCPXML/OTIO como fallback.

Referencia: `docs/adr/0002-stack-inicial-fase-1.md`.

### 0.4 Proceso de fases

Checklist:

- [x] Crear indice de fases.
- [x] Crear estado global.
- [x] Crear plantilla de actualizacion.
- [x] Crear detalle de Fase 0 a Fase 4.
- [x] Crear backlog transversal.
- [x] Usar este proceso en el primer cambio de implementacion real.

Criterio de aceptacion:

- Ante cualquier tarea futura, se puede identificar que fase toca y que markdown debe actualizarse.

Evidencia:

- Este cierre de Fase 0 actualiza el archivo de fase, `estado-global.md`, `docs/09-riesgos-decisiones.md`, `docs/10-preparacion-fase-1.md` y ADRs nuevos.

## Criterios para cerrar la fase

- [x] Todas las decisiones necesarias para iniciar Fase 1 estan tomadas o explicitamente aplazadas.
- [x] La skill local pasa validacion.
- [x] `estado-global.md` refleja el estado real.
- [x] El usuario acepta preparar el inicio de Fase 1 sin implementarla todavia.

## Riesgos

- Fase 1 podria desviarse si se empieza codigo sin actualizar sus checklists.
- El stack elegido puede requerir ajuste si el empaquetado local presenta friccion.
- La eleccion de modelo VLM local sigue aplazada para no bloquear el MVP.

## Evidencia

- `docs/`
- `docs/10-preparacion-fase-1.md`
- `docs/adr/0002-stack-inicial-fase-1.md`
- `docs/adr/0003-convenciones-repositorio.md`
- `implementación y fases/`
- `skills/autoreelgen-project/`

## Registro de cierre

### 2026-05-29 - Cierre documental de Fase 0

Estado: Completado
Tipo: Documentacion / Arquitectura / Proceso

Cambios:

- Cerradas las decisiones abiertas que bloqueaban Fase 1.
- Registrado stack inicial y estructura prevista.
- Registradas convenciones de rama y commits.
- Preparados tests de aceptacion para convertir en automatizados durante Fase 1.
- Sin codigo de producto creado.

Evidencia:

- `docs/10-preparacion-fase-1.md`
- `docs/adr/0002-stack-inicial-fase-1.md`
- `docs/adr/0003-convenciones-repositorio.md`
- Validacion de skill local ejecutada al cierre.
