# Fase 1 - MVP Local Funcional

## Objetivo

Construir una primera version usable desde interfaz grafica que permita seleccionar brutos y audio, analizar de forma local, generar un `EditDecisionPlan` y exportar una timeline basica a Resolve o a un formato intermedio.

## Estado

Estado actual: Pendiente.

No debe iniciarse codigo de esta fase hasta cerrar o aplazar las decisiones tecnicas de Fase 0.

## Resultado esperado

El usuario abre la app sin parametros, selecciona medios, pulsa analizar, revisa una propuesta basica y genera una salida editable.

## Entregables

- Aplicacion arrancable sin parametros.
- Proyecto local persistente.
- UI de seleccion de brutos y audio.
- Configuracion basica visible.
- Registro inicial de proveedores locales.
- Pipeline minimo de audio.
- Pipeline minimo de video.
- Planner inicial.
- Preview basico de decisiones.
- Exportacion JSON.
- Exportacion Resolve basica o FCPXML/OTIO si Resolve no esta disponible.
- Tests de contratos y planner.

## Checklist principal

- [ ] Elegir stack de UI.
- [ ] Definir estructura del proyecto de codigo.
- [ ] Implementar arranque simple.
- [ ] Implementar creacion/apertura de proyecto.
- [ ] Implementar selectores de archivos/carpetas.
- [ ] Implementar configuracion basica desde UI.
- [ ] Implementar job queue local.
- [ ] Implementar escaneo de medios.
- [ ] Implementar transcripcion local inicial.
- [ ] Implementar deteccion de escenas inicial.
- [ ] Implementar contratos `ProjectConfig`, `AudioAnalysis`, `VisualAnalysis`, `EditDecisionPlan`.
- [ ] Implementar planner inicial.
- [ ] Implementar preview basico.
- [ ] Implementar exportador JSON.
- [ ] Implementar exportador Resolve o alternativa FCPXML/OTIO.
- [ ] Implementar tests minimos.
- [ ] Actualizar documentacion y estado de fase.

## Tareas detalladas

### 1.1 Decision de stack

Checklist:

- [ ] Comparar PySide6, Tauri/React, Electron y web local.
- [ ] Evaluar empaquetado en Windows.
- [ ] Evaluar integracion con Python y trabajos largos.
- [ ] Evaluar preview de miniaturas y timeline.
- [ ] Registrar decision en `docs/09-riesgos-decisiones.md` o ADR.

Criterio de aceptacion:

- Hay una decision escrita que justifica el stack y sus tradeoffs.

### 1.2 Estructura de proyecto

Checklist:

- [ ] Crear estructura de carpetas de codigo segun `docs/02-arquitectura.md`.
- [ ] Separar UI, orquestador, modelos, analisis, planner, storage y exportadores.
- [ ] Definir convencion de configuracion global y por proyecto.
- [ ] Definir ubicacion de cache y artefactos generados.
- [ ] Evitar hardcodear modelos o rutas de usuario.

Criterio de aceptacion:

- La estructura inicial permite agregar proveedores y exportadores sin mezclar responsabilidades.

### 1.3 Aplicacion arrancable sin parametros

Checklist:

- [ ] Crear entrada principal de app.
- [ ] Arrancar sin argumentos obligatorios.
- [ ] Mostrar pantalla inicial de proyectos.
- [ ] Permitir abrir ultimo proyecto.
- [ ] Manejar errores de arranque con mensaje visual.

Criterio de aceptacion:

- El usuario puede abrir la app sin terminal ni parametros.

### 1.4 Proyecto local y configuracion

Checklist:

- [ ] Crear modelo de proyecto.
- [ ] Guardar nombre, rutas, formato, estilo y proveedores.
- [ ] Permitir editar configuracion desde UI.
- [ ] Persistir cambios de forma segura.
- [ ] Validar rutas inexistentes o movidas.

Criterio de aceptacion:

- Cerrar y abrir la app conserva el proyecto y su configuracion.

### 1.5 Ingesta de medios

Checklist:

- [ ] Escanear carpeta de brutos.
- [ ] Detectar extensiones soportadas.
- [ ] Extraer metadatos basicos con herramienta local.
- [ ] Mostrar listado de medios en UI.
- [ ] Registrar errores por archivo sin detener todo el job.

Criterio de aceptacion:

- Un archivo corrupto no rompe el analisis completo.

### 1.6 Audio minimo

Checklist:

- [ ] Integrar primer proveedor local de transcripcion.
- [ ] Generar timestamps por segmento.
- [ ] Segmentar por frases o pausas.
- [ ] Guardar `AudioAnalysis`.
- [ ] Mostrar transcripcion en UI.

Criterio de aceptacion:

- Un audio corto produce segmentos usables para planificar cortes.

### 1.7 Video minimo

Checklist:

- [ ] Detectar escenas.
- [ ] Extraer keyframes o miniaturas.
- [ ] Generar descripcion simple o tags iniciales.
- [ ] Guardar `VisualAnalysis`.
- [ ] Mostrar escenas detectadas en UI.

Criterio de aceptacion:

- Cada bruto analizado produce escenas con inicio, fin y miniatura.

### 1.8 Planner inicial

Checklist:

- [ ] Construir consulta visual por segmento.
- [ ] Buscar candidatos.
- [ ] Aplicar scoring inicial.
- [ ] Evitar repeticion inmediata de mismo bruto.
- [ ] Ajustar duracion al segmento de audio.
- [ ] Guardar razones y confianza.

Criterio de aceptacion:

- Cada segmento obtiene una decision o una razon clara de ausencia.

### 1.9 Preview basico

Checklist:

- [ ] Mostrar timeline propuesta.
- [ ] Mostrar segmento de audio, clip elegido, razon y confianza.
- [ ] Mostrar alternativas si existen.
- [ ] Permitir regenerar toda la propuesta.
- [ ] Preparar bloqueo manual aunque no sea avanzado todavia.

Criterio de aceptacion:

- El usuario puede inspeccionar la propuesta antes de exportar.

### 1.10 Exportacion

Checklist:

- [ ] Exportar `EditDecisionPlan` a JSON.
- [ ] Validar rangos antes de exportar.
- [ ] Detectar Resolve disponible si se implementa API directa.
- [ ] Crear timeline no destructiva o archivo alternativo.
- [ ] Reportar resultado en `ExportResult`.

Criterio de aceptacion:

- Siempre queda un JSON depurable aunque falle Resolve.

### 1.11 Tests y validacion

Checklist:

- [ ] Test de contratos.
- [ ] Test de conversion segundos/frames.
- [ ] Test de planner con datos sinteticos.
- [ ] Test de proveedor falso para validar swappability.
- [ ] Test de proyecto minimo.

Criterio de aceptacion:

- El MVP no depende de medios reales para validar la logica critica.

## Criterios para cerrar la fase

- [ ] App abre sin parametros.
- [ ] Proyecto minimo funciona de inicio a salida.
- [ ] Hay preview antes de exportar.
- [ ] Hay JSON depurable.
- [ ] Hay al menos una ruta de salida editable.
- [ ] Tests criticos pasan.
- [ ] Fase documentada con evidencia.

## Riesgos

- Intentar demasiada calidad visual en el MVP.
- Crear una UI incompleta con configuracion oculta.
- Acoplar el planner al proveedor local inicial.
- Depender de Resolve para validar todo.
