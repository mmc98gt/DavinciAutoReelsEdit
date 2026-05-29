# Requisitos

## Requisitos funcionales

### Proyecto y entrada

- Crear, abrir y guardar proyectos desde la UI.
- Seleccionar carpeta de brutos desde un selector visual.
- Seleccionar audio principal desde un selector visual.
- Detectar videos, audios y metadatos sin configuracion manual obligatoria.
- Permitir formatos verticales, horizontales y cuadrados.
- Permitir presets de plataforma: Reels, TikTok, Shorts, YouTube horizontal y personalizado.

### Analisis

- Transcribir audio principal con timestamps.
- Segmentar la transcripcion por frases, pausas o beats.
- Extraer metadatos de video y audio.
- Detectar escenas y planos naturales.
- Extraer keyframes y miniaturas.
- Generar captions visuales por escena.
- Generar embeddings para busqueda semantica.
- Calcular senales de calidad: nitidez, exposicion, movimiento, presencia de caras, estabilidad y duracion util.
- Cachear resultados para no repetir analisis de clips ya procesados.

### Planificacion de montaje

- Generar decisiones de edicion por segmento de audio.
- Priorizar coincidencia semantica entre frase y escena.
- Evitar repeticion excesiva del mismo bruto.
- Respetar duraciones minimas y maximas de plano.
- Permitir cortes por frase, pausa, beat o modo hibrido.
- Explicar cada decision con razon, score y alternativas.
- Permitir regenerar todo el montaje o solo segmentos concretos.

### Interfaz

- Ejecutar la aplicacion sin parametros de entrada.
- Exponer configuracion avanzada sin bloquear el flujo basico.
- Cambiar proveedor/modelo en ejecucion cuando la tarea no este ya bloqueada por un job activo.
- Mostrar estado de analisis, logs comprensibles y errores accionables.
- Permitir revisar escenas candidatas, bloquear elecciones y reemplazar clips.
- Permitir guardar perfiles de estilo reutilizables.

### Resolve y salida

- Generar un archivo intermedio de decisiones de edicion.
- Enviar timeline a DaVinci Resolve cuando este abierto y disponible.
- Soportar salida alternativa mediante FCPXML, OTIO o JSON aunque Resolve no este abierto.
- Colocar audio principal en pista de audio.
- Colocar clips de video en pistas configurables.
- Anadir marcadores con razones de edicion y confianza.
- Mantener la timeline editable manualmente.

## Requisitos no funcionales

- Privacidad: modo completamente local sin llamadas externas.
- Rendimiento: analisis incremental y cache persistente.
- Observabilidad: logs por job y trazas de cada decision.
- Portabilidad: Windows como prioridad inicial; diseno preparado para macOS y Linux.
- Robustez: recuperacion de errores por archivo corrupto, modelo no disponible o Resolve cerrado.
- Extensibilidad: proveedores de IA y exportadores deben poder anadirse sin reescribir el pipeline.

## Restricciones

- No debe requerir argumentos CLI para uso normal.
- No debe depender de un unico modelo.
- No debe exigir cloud para tareas criticas.
- No debe acoplar el planificador a DaVinci Resolve.
- No debe mezclar analisis, planificacion, UI y exportacion en un unico modulo.

## Criterios de aceptacion del MVP

- El usuario abre la app sin parametros.
- El usuario selecciona brutos y audio desde UI.
- El sistema genera una primera timeline para un audio de 30 a 60 segundos.
- El usuario puede revisar el plan antes de enviarlo a Resolve.
- Resolve recibe una timeline editable con audio, clips y marcadores.
- El mismo bruto no se reanaliza si no ha cambiado.
