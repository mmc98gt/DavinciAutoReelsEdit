# Configuracion Desde Interfaz

## Regla principal

Todo comportamiento relevante debe poder configurarse desde la interfaz grafica. La linea de comandos puede existir para desarrollo o automatizacion interna, pero no debe ser el flujo normal del usuario.

## Niveles de configuracion

- Global: preferencias de app, proveedores, rutas de cache y limites.
- Proyecto: medios, formato, estilo, destino y modelos usados.
- Job: parametros concretos de una ejecucion.
- Segmento: overrides manuales por frase o rango.

## Matriz de configuracion

| Area | Opciones UI | Nivel |
| --- | --- | --- |
| Proyecto | nombre, carpeta, idioma, fps, resolucion, plataforma | Proyecto |
| Entrada | carpeta de brutos, audio principal, musica opcional, exclusiones | Proyecto |
| Formato | vertical, horizontal, cuadrado, resolucion custom, safe areas | Proyecto |
| Estilo | ritmo, energia, densidad de cortes, tono, tipo de contenido | Proyecto |
| Duracion | duracion objetivo, min/max de plano, tolerancia de ajuste | Proyecto |
| Audio | proveedor ASR, idioma, diarizacion, segmentacion, beat detection | Proyecto/Job |
| Vision | detector de escenas, captions, embeddings, keyframes por escena | Proyecto/Job |
| Modelos | proveedor por capacidad, modelo, endpoint, API key, cuantizacion, fallback | Global/Proyecto |
| Scoring | pesos de semantica, calidad, movimiento, diversidad, duracion | Proyecto |
| Privacidad | local-only, permitir cloud, pedir confirmacion antes de subir medios | Global/Proyecto |
| Cache | ubicacion, limpiar, reusar, invalidar por modelo o parametros | Global/Proyecto |
| Resolve | modo API, formato alternativo, proyecto activo, pistas, marcadores | Proyecto |
| Preview | mostrar razones, confianza, alternativas, miniaturas, waveform | Global/Proyecto |
| Exportacion | JSON, Resolve, FCPXML, OTIO, sobrescribir o versionar | Job |

## Flujo basico de UI

1. Inicio: abrir proyecto, crear proyecto o usar ultimo.
2. Medios: seleccionar brutos y audio.
3. Perfil: elegir preset de estilo y plataforma.
4. Modelos: usar preset local/hibrido/cloud o personalizar.
5. Analisis: ejecutar y ver progreso.
6. Preview: revisar timeline propuesta.
7. Ajuste: bloquear/reemplazar/regenerar.
8. Exportar: enviar a Resolve o guardar archivo intermedio.

## Modo simple y modo avanzado

El modo simple debe mostrar solo:

- Carpeta de brutos.
- Audio principal.
- Formato.
- Estilo.
- Modo de modelos.
- Boton analizar.
- Boton crear timeline.

El modo avanzado debe exponer todo lo demas sin obligar al usuario a tocarlo.

## Cambio de modelos en ejecucion

Debe permitirse cambiar proveedores mientras no rompa un job activo. Reglas:

- Si un job no ha empezado una etapa, puede usar el nuevo proveedor.
- Si una etapa ya produjo cache, la UI debe preguntar si reutiliza o reanaliza.
- Si un modelo falla, el sistema puede ofrecer fallback local/cloud segun politica.
- Si el modo es local-only, no se debe llamar a cloud sin confirmacion explicita.

## Presets iniciales

- Local equilibrado: privacidad y coste bajo.
- Hibrido calidad: analisis local con reranking/captions complejos en cloud.
- Cloud rapido: maxima calidad inicial, coste y privacidad asumidos por el usuario.
- Bajo consumo: menos keyframes, modelos pequenos, analisis mas rapido.
- Calidad maxima: mas keyframes, reranking intensivo y validacion adicional.
