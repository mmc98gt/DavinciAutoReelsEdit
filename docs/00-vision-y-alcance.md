# Vision y Alcance

## Vision

AutoReelGen es una aplicacion local-first para crear timelines automaticas a partir de un audio principal y una carpeta de brutos. El sistema analiza el audio, entiende visualmente los clips, decide que fragmentos encajan con cada frase y envia una timeline editable a DaVinci Resolve.

## Usuario objetivo

- Creadores de reels, shorts y videos sociales que trabajan con mucho b-roll.
- Editores que quieren una primera version automatica para luego pulir manualmente.
- Equipos que necesitan repetir estilos de montaje con consistencia.

## Propuesta de valor

- Reducir el tiempo de seleccion y montaje inicial.
- Reutilizar analisis de clips mediante cache.
- Mantener control manual y trazabilidad de cada decision.
- Poder trabajar offline con modelos locales y escalar a modelos cloud cuando se necesite mas calidad.

## Alcance inicial

- Aplicacion de escritorio o web local con UI completa.
- Seleccion de carpeta de brutos, audio principal, perfil de estilo y destino de salida.
- Analisis de audio con timestamps.
- Segmentacion de brutos en escenas.
- Captions, embeddings y scores visuales.
- Matching semantico entre frases y escenas.
- Generacion de un contrato de decisiones de edicion.
- Creacion o importacion de timeline en DaVinci Resolve.
- Vista previa y edicion manual basica antes de enviar a Resolve.

## Fuera de alcance inicial

- Edicion final perfecta sin intervencion humana.
- Sustituir todas las herramientas de Resolve.
- Generacion avanzada de efectos Fusion en el MVP.
- Edicion colaborativa multiusuario en tiempo real.
- Dependencia obligatoria de servicios cloud.

## Principios

- UI primero: ninguna funcion importante debe depender de argumentos CLI.
- Configuracion maxima: modelos, perfiles, pesos, rutas, formatos, cache y Resolve deben poder ajustarse desde interfaz.
- Local-first: priorizar privacidad, coste bajo y funcionamiento offline.
- Proveedor intercambiable: cada tarea de IA debe aceptar backend local, cloud o hibrido.
- Contratos explicitos: todo paso critico debe producir datos inspeccionables.
- Resolve como ensamblador: la inteligencia vive en AutoReelGen; Resolve recibe medios, rangos, pistas y marcadores.
