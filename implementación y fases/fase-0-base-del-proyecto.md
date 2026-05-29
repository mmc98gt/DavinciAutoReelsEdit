# Fase 0 - Base del Proyecto

## Objetivo

Dejar clara la direccion del producto antes de escribir codigo: vision, requisitos, arquitectura, configuracion UI, estrategia de modelos, contratos, integracion con Resolve, validacion y proceso de seguimiento.

## Estado

Estado actual: En progreso documental.

La base inicial ya existe, pero esta fase debe cerrarse formalmente cuando los documentos sean revisados y se acepten como fuente de verdad para empezar la Fase 1.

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
- [ ] Revisar y aprobar decisiones abiertas.
- [ ] Definir stack inicial de Fase 1.
- [ ] Definir estructura inicial del repositorio para codigo futuro.
- [ ] Definir convencion de ramas y commits.

## Tareas detalladas

### 0.1 Vision y alcance

Checklist:

- [x] Describir usuario objetivo.
- [x] Describir propuesta de valor.
- [x] Separar alcance inicial de fuera de alcance.
- [x] Fijar principios: UI primero, local-first, proveedor intercambiable y contratos explicitos.
- [ ] Revisar si el nombre AutoReelGen sera definitivo.

Criterio de aceptacion:

- Cualquier agente puede leer `docs/00-vision-y-alcance.md` y entender que producto se quiere construir y que no debe construir todavia.

### 0.2 Requisitos

Checklist:

- [x] Definir entrada de proyecto y medios.
- [x] Definir requisitos de analisis de audio y video.
- [x] Definir requisitos de planificacion de montaje.
- [x] Definir requisitos de UI.
- [x] Definir requisitos de Resolve y salida.
- [x] Definir restricciones no negociables.
- [ ] Convertir requisitos criticos en tests de aceptacion cuando empiece codigo.

Criterio de aceptacion:

- Los requisitos impiden crear una herramienta CLI-only o dependiente de un unico proveedor.

### 0.3 Arquitectura

Checklist:

- [x] Separar UI, orquestador, analisis, planner, almacenamiento y exportadores.
- [x] Definir capacidades de proveedores de IA.
- [x] Definir flujo principal.
- [x] Definir persistencia esperada.
- [ ] Elegir stack concreto de UI y backend.
- [ ] Definir estructura real de paquetes al iniciar Fase 1.

Criterio de aceptacion:

- La arquitectura permite cambiar modelos y exportadores sin reescribir el planner.

### 0.4 Proceso de fases

Checklist:

- [x] Crear indice de fases.
- [x] Crear estado global.
- [x] Crear plantilla de actualizacion.
- [x] Crear detalle de Fase 0 a Fase 4.
- [x] Crear backlog transversal.
- [ ] Usar este proceso en el primer cambio de implementacion real.

Criterio de aceptacion:

- Ante cualquier tarea futura, se puede identificar que fase toca y que markdown debe actualizarse.

## Criterios para cerrar la fase

- [ ] Todas las decisiones necesarias para iniciar Fase 1 estan tomadas o explicitamente aplazadas.
- [ ] La skill local pasa validacion.
- [ ] `estado-global.md` refleja el estado real.
- [ ] El usuario acepta iniciar implementacion.

## Riesgos

- Empezar a programar sin decidir stack UI.
- Sobredocumentar sin convertirlo en tareas accionables.
- No actualizar fases durante cambios futuros.

## Evidencia

- `docs/`
- `implementación y fases/`
- `skills/autoreelgen-project/`
