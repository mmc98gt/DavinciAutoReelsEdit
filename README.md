# AutoReelGen

MVP local-first para analizar brutos y audio, generar un `EditDecisionPlan` auditable y exportar una salida editable en JSON/FCPXML.

## Ejecutar la app local

```bash
python3 -m app.backend.main
```

Abre la interfaz en `http://127.0.0.1:8765`.

El servidor usa FastAPI/Uvicorn si estan instalados. Si no lo estan, arranca con un servidor HTTP de la libreria estandar para mantener el MVP usable sin dependencias previas.

La UI moderna usa HTML, CSS y JavaScript ES modules servidos como archivos estaticos. No requiere Node.js, npm ni un build frontend para correr.

## Probar el nucleo

```bash
python3 -m unittest discover -s tests -p 'test*.py'
```

## Flujo MVP

1. Crear o abrir un proyecto local.
2. Configurar carpeta de brutos y audio principal.
3. Ejecutar analisis desde la UI.
4. Revisar segmentos, clips elegidos, razones, confianza y alternativas.
5. Consultar exports en la carpeta `exports/` del proyecto.

La UI incluye botones `Seleccionar` para elegir la carpeta del proyecto, los brutos y el audio con dialogos nativos. El audio principal puede ser WAV, MP3, M4A, AAC, FLAC, OGG, OPUS o AIFF. La transcripcion inicial lee un `.txt` junto al audio, por ejemplo `voz.txt`; si no existe, genera un segmento placeholder. La deteccion visual inicial divide cada bruto en escenas simples y crea thumbnails cuando `ffmpeg` esta disponible.

La configuracion avanzada permite definir politica local/hibrida/cloud, modelos y credenciales de proveedor. Las API keys se guardan en la configuracion local del proyecto.
