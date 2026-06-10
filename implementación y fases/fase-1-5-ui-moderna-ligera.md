# Fase 1.5 - UI Moderna Ligera

## Objetivo

Mejorar radicalmente la experiencia visual y de uso de la interfaz sin convertir el MVP local en un proyecto pesado de instalar, compilar o mantener.

La prioridad es que un usuario pueda seguir ejecutando la app con un comando simple y pocas dependencias, idealmente:

```bash
python3 -m app.backend.main
```

## Estado

Estado actual: Completado.

Depende de la Fase 1 MVP local funcional. No cambia contratos de analisis ni planner salvo que la UI necesite campos derivados para mostrar mejor la informacion.

## Resultado esperado

El usuario abre AutoReelGen y encuentra una app local con apariencia de producto moderno: navegacion clara, buen uso del espacio, estados visibles, configuracion entendible, preview mucho mas visual y un flujo guiado desde proyecto hasta exportacion.

## Decision inicial recomendada

Stack elegido para esta fase:

- Backend actual en Python/FastAPI o servidor stdlib como fallback.
- Frontend web local con HTML moderno, CSS avanzado y JavaScript ES modules.
- Componentes ligeros mediante ES modules (`api.js`, `state.js`, `render.js`, `dom.js`).
- Sin bundler obligatorio en el camino feliz.
- Sin Node.js obligatorio para correr la app.
- Librerias visuales solo si se pueden versionar como assets locales pequenos o reemplazar facilmente.

Motivo:

- Mantiene la instalacion muy ligera.
- Evita obligar al usuario a instalar Node, npm, Vite, Electron o toolchains de escritorio para probar la app.
- Permite una UI mucho mas cuidada que la actual con CSS Grid, custom properties, componentes nativos, drag/drop, tabs, panels, toasts, skeletons y estados de progreso.
- Deja abierta una migracion futura a React/Vite, Svelte o Tauri si el producto lo exige, sin bloquear el presente.

Alternativas a evaluar, no recomendadas como primera opcion:

- React + Vite: moderno y productivo, pero introduce Node/npm y build step.
- Svelte + Vite: muy buena ergonomia y bundles pequenos, pero tambien requiere Node/npm.
- Tauri + frontend moderno: buena ruta de escritorio, pero aumenta complejidad de instalacion.
- Electron: muy flexible, pero demasiado pesado para esta prioridad.

## Entregables

- Rediseño visual completo de la app.
- Sistema visual local: colores, tipografia, espaciado, iconos, estados y componentes base.
- Navegacion por flujo: Proyecto, Medios, Analisis, Preview, Exportacion.
- Pantalla inicial de proyectos mucho mas cuidada.
- Configuracion simple/avanzada separada.
- Selectores de rutas mas claros, con validacion visible.
- Botones de seleccion de rutas con dialogo nativo local.
- Configuracion visible de modelos, endpoint y API key.
- Audio principal con formatos comunes, no solo WAV.
- Panel de progreso de jobs.
- Preview de timeline mas visual.
- Cards de segmentos con clip, razon, confianza y alternativas.
- Panel de medios con estados por archivo.
- Panel de exports con acciones claras.
- Estados vacios, error, loading y success.
- Responsive desktop y portatil.
- Verificacion visual con navegador integrado.
- Documentacion de como correr la UI sin instalar toolchain frontend.

## Checklist principal

- [x] Definir direccion visual.
- [x] Decidir stack final de UI ligera.
- [x] Crear sistema de diseño base.
- [x] Refactorizar UI actual en componentes.
- [x] Mejorar pantalla de proyecto.
- [x] Mejorar configuracion de medios.
- [x] Crear flujo guiado por pasos.
- [x] Mejorar panel de analisis/jobs.
- [x] Crear preview visual de timeline.
- [x] Mejorar vista de transcripcion.
- [x] Mejorar vista de medios y escenas.
- [x] Mejorar vista de exports.
- [x] Añadir estados de carga y errores.
- [x] Añadir responsive polishing.
- [x] Añadir prueba visual/manual documentada.
- [x] Actualizar documentacion y estado de fase.

## Tareas detalladas

### 1.5.1 Decision de stack ligero

Checklist:

- [x] Confirmar si se mantiene no-build web stack.
- [x] Evaluar si alguna libreria pequeña aporta valor real.
- [x] Definir politica de assets locales.
- [x] Definir si TypeScript queda aplazado o se usa solo con build opcional.
- [x] Registrar decision en `docs/09-riesgos-decisiones.md` o ADR si cambia la arquitectura.

Criterio de aceptacion:

- La app puede correr sin instalar Node.js ni ejecutar build frontend.

### 1.5.2 Direccion visual

Checklist:

- [x] Definir personalidad visual: herramienta creativa, clara y profesional.
- [x] Crear paleta con contraste suficiente.
- [x] Definir escala tipografica.
- [x] Definir ritmo de espaciado.
- [x] Definir estilos de botones, inputs, tabs, panels, badges, toasts y progress.
- [x] Evitar apariencia de landing page o dashboard generico.

Criterio de aceptacion:

- La primera pantalla comunica producto real, no prototipo tecnico.

### 1.5.3 Arquitectura de frontend

Checklist:

- [x] Separar estado, cliente API, render y componentes.
- [x] Crear componentes reutilizables sin framework pesado.
- [x] Mantener los endpoints actuales.
- [x] Evitar mezclar logica de planner en frontend.
- [x] Documentar convenciones de componentes.

Criterio de aceptacion:

- Agregar una nueva vista no requiere duplicar HTML y handlers por toda la app.

### 1.5.4 Flujo guiado

Checklist:

- [x] Crear layout principal con sidebar o rail de pasos.
- [x] Mostrar estado de cada paso.
- [x] Habilitar/deshabilitar acciones segun datos disponibles.
- [x] Mostrar ultimo proyecto y proyectos recientes si existen.
- [x] Preparar estados para job en cola, corriendo, exito y fallo.

Criterio de aceptacion:

- El usuario entiende que hacer despues sin leer documentacion.

### 1.5.5 Configuracion simple y avanzada

Checklist:

- [x] Mostrar modo simple por defecto.
- [x] Agrupar configuracion avanzada en secciones colapsables.
- [x] Validar rutas visualmente.
- [x] Mostrar privacidad/proveedores de forma comprensible.
- [x] Evitar que controles avanzados bloqueen el flujo basico.

Criterio de aceptacion:

- Un usuario nuevo puede analizar un proyecto tocando solo nombre, brutos y audio.

### 1.5.6 Preview visual

Checklist:

- [x] Representar segmentos como timeline horizontal o lista secuencial rica.
- [x] Mostrar miniatura cuando exista.
- [x] Mostrar duracion de segmento y clip.
- [x] Mostrar confianza con color y texto.
- [x] Mostrar razon de seleccion.
- [x] Mostrar alternativas de forma compacta.
- [x] Preparar espacio para bloqueo manual futuro.

Criterio de aceptacion:

- El usuario puede evaluar la propuesta de montaje sin leer JSON.

### 1.5.7 Calidad y responsive

Checklist:

- [x] Verificar desktop ancho.
- [x] Verificar portatil 1280x720.
- [x] Verificar ancho estrecho tipo tablet.
- [x] Evitar solapes de texto.
- [x] Evitar scroll innecesario en controles principales.
- [x] Revisar contraste.
- [x] Revisar consola sin errores.

Criterio de aceptacion:

- La UI se ve pulida y usable en los tamaños normales de trabajo.

## Criterios para cerrar la fase

- [x] La app sigue arrancando con `python3 -m app.backend.main`.
- [x] No hay dependencia obligatoria de Node/npm para correr.
- [x] La UI tiene una direccion visual consistente.
- [x] El flujo principal esta guiado por pasos.
- [x] El preview de timeline es claramente mas visual.
- [x] Los estados de carga, error y exito son visibles.
- [x] Se verifico en navegador integrado.
- [x] La documentacion explica el stack y como correrlo.

## Evidencia de implementacion

- UI principal rediseñada: `app/frontend/src/index.html`.
- Sistema visual responsive: `app/frontend/src/app/styles.css`.
- Frontend modular sin bundler: `app/frontend/src/app/api.js`, `app/frontend/src/app/state.js`, `app/frontend/src/app/dom.js`, `app/frontend/src/app/render.js`, `app/frontend/src/app/app.js`.
- Miniaturas locales servibles desde la UI: endpoint `/api/files` en `app/backend/api/app.py` y `app/backend/main.py`.
- Dialogos nativos de rutas: endpoint `/api/dialog/path` y `app/backend/dialogs.py`.
- Configuracion de modelos/API keys persistida en `ProviderConfig`.
- Tests backend existentes: `python3 -m unittest discover -s tests -p 'test*.py'`.
- Verificacion visual: navegador integrado en `http://127.0.0.1:8765`, consola sin errores, checks responsive 1280x720 y 760x720 sin overflow horizontal.

## Convenciones frontend

- `api.js`: llamadas HTTP.
- `state.js`: estado en memoria.
- `render.js`: componentes y vistas.
- `dom.js`: utilidades de DOM, formato y sanitizacion.
- `app.js`: wiring de eventos y flujo.

No hay build frontend obligatorio. TypeScript queda aplazado para una ruta opcional futura si se adopta Vite/Svelte/React.

## Actualizacion de ergonomia

- La pantalla de proyecto incluye botones `Seleccionar` para proyecto, brutos y audio.
- El selector de audio acepta formatos comunes: WAV, MP3, M4A, AAC, FLAC, OGG, OPUS y AIFF.
- La seccion `Modelos y API keys` permite guardar modelo de transcripcion, modelo de vision, proveedor cloud, endpoint/base URL y API key en la configuracion local del proyecto.

## Riesgos

- Intentar resolver empaquetado de escritorio antes de tiempo.
- Meter un framework pesado solo por estetica.
- Crear una UI bonita pero dificil de mantener sin componentes claros.
- Hacer controles decorativos sin mejorar el flujo real.
- Depender de assets CDN o internet para que la app se vea bien.
