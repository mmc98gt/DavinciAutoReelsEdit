# Backlog Transversal

Este backlog recoge tareas que cruzan varias fases o que no deben bloquear el avance inmediato.

## Infraestructura y repositorio

- [ ] Definir rama principal definitiva.
- [ ] Crear politica de commits.
- [ ] Definir versionado de la app.
- [ ] Definir convencion de releases.
- [ ] Definir estructura de issues o tareas si se usa GitHub Projects.
- [ ] Agregar licencia cuando se decida distribucion.

## Calidad y pruebas

- [ ] Crear dataset minimo de prueba con medios pequenos.
- [ ] Crear proveedores falsos para tests.
- [ ] Crear tests de contratos.
- [ ] Crear tests de planner.
- [ ] Crear tests de exportadores.
- [ ] Crear pruebas de UI para flujo basico.
- [ ] Definir benchmarks de rendimiento.

## Seguridad y privacidad

- [ ] Definir almacenamiento seguro de claves API.
- [ ] Definir politica local-only.
- [ ] Registrar datos enviados a cloud.
- [ ] Permitir borrar cache sensible.
- [ ] Documentar riesgos de privacidad por proveedor.

## Distribucion

- [ ] Definir instalador Windows.
- [ ] Definir estrategia para modelos locales.
- [ ] Definir deteccion de GPU.
- [ ] Definir requisitos minimos de hardware.
- [ ] Preparar futura compatibilidad macOS/Linux.

## UX

- [ ] Definir flujo simple completo.
- [ ] Definir modo avanzado.
- [ ] Definir nomenclatura de perfiles.
- [ ] Definir estados visuales de jobs.
- [ ] Definir mensajes de error accionables.
- [ ] Definir preview de timeline.

## Modelos

- [ ] Evaluar modelos locales de transcripcion.
- [ ] Evaluar modelos locales de captions.
- [ ] Evaluar embeddings visuales.
- [ ] Evaluar reranking local.
- [ ] Definir matriz de coste/calidad por proveedor.

## Resolve e interoperabilidad

- [ ] Validar versiones de Resolve soportadas.
- [ ] Validar rutas SDK en Windows.
- [ ] Evaluar FCPXML frente a OTIO para MVP.
- [ ] Definir estrategia de bins.
- [ ] Definir estrategia de pistas.
- [ ] Definir exportacion no destructiva.

## Reglas de mantenimiento

- Si una tarea transversal se vuelve necesaria para cerrar una fase, moverla o duplicarla en el archivo de fase correspondiente.
- Si una tarea queda obsoleta, marcarla con nota y razon.
- Si una tarea requiere decision arquitectonica, crear o actualizar ADR.
