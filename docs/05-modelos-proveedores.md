# Modelos y Proveedores

## Objetivo

AutoReelGen debe soportar cualquier modelo o forma de trabajo razonable mediante un registro de capacidades. El producto no debe depender de un proveedor unico.

## Capacidades

| Capacidad | Local recomendado | Cloud posible | Uso |
| --- | --- | --- | --- |
| Transcripcion | faster-whisper, WhisperX, whisper.cpp | OpenAI, otros ASR | Voz principal y timestamps |
| Diarizacion | pyannote local | APIs ASR con diarizacion | Separar hablantes |
| Segmentacion texto | spaCy, reglas, LLM local | LLM cloud | Frases y unidades de montaje |
| Embedding texto | Sentence Transformers | OpenAI, Cohere, Voyage | Busqueda semantica |
| Embedding imagen | OpenCLIP, ImageBind | APIs multimodales | Relacion texto/imagen |
| Caption imagen/video | Qwen VL, LLaVA, modelos VLM locales | OpenAI vision, Gemini, Claude | Descripcion de escenas |
| Reranking | LLM local | LLM cloud | Elegir mejores candidatos |
| Planificacion creativa | LLM local | LLM cloud | Mejorar narrativa |
| Beat detection | librosa | no necesario | Cortes al ritmo |

## Modos

### Local-first

Prioridad para privacidad y coste bajo. Debe funcionar sin conexion si todos los modelos estan instalados.

Ventajas:

- Coste bajo.
- Privacidad.
- Control sobre hardware.

Riesgos:

- Instalacion mas pesada.
- Calidad variable segun GPU/modelo.
- Latencia alta en equipos modestos.

### Cloud-first

Prioridad para calidad rapida. Util para prototipos y contenido complejo.

Ventajas:

- Mejor razonamiento multimodal.
- Menos configuracion local.
- Buen fallback si el hardware local no llega.

Riesgos:

- Coste.
- Dependencia de red.
- Privacidad y limites de subida.

### Hibrido

Modo recomendado para producto: analisis repetitivo local y uso selectivo de cloud para decisiones dificiles.

Ejemplo:

- Local: ffmpeg, escenas, transcripcion, embeddings, cache.
- Cloud: captions complejos, reranking final o interpretacion creativa.

## Registro de proveedores

Cada proveedor debe declarar:

- Nombre visible.
- Capacidades soportadas.
- Modelos disponibles.
- Requisitos: GPU, RAM, endpoint, clave API, licencia.
- Coste estimado si aplica.
- Politica de privacidad.
- Estado de salud.
- Parametros editables desde UI.

## Fallbacks

Reglas recomendadas:

- Si falla un proveedor local y hay cloud permitido, ofrecer cambiar.
- Si falla cloud, intentar local si existe capacidad equivalente.
- Si no hay proveedor valido, bloquear solo la etapa afectada.
- Nunca subir medios a cloud si el proyecto esta en local-only.

## Versionado de cache

La cache debe incluir:

- Hash del archivo.
- Capacidad usada.
- Proveedor.
- Modelo.
- Version del modelo si esta disponible.
- Parametros relevantes.

Esto evita reutilizar analisis incompatible cuando el usuario cambia modelos o configuracion.
