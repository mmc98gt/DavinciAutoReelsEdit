# Riesgos y Decisiones Abiertas

## Riesgos principales

### Calidad semantica insuficiente

Riesgo: el sistema elige clips literalistas o poco narrativos.

Mitigacion:

- Captions mas ricos.
- Reranking de candidatos.
- Perfiles de estilo.
- Alternativas visibles por segmento.
- Feedback manual y regeneracion parcial.

### Coste computacional alto

Riesgo: analizar brutos largos consume demasiado tiempo/GPU.

Mitigacion:

- Cache por hash.
- Proxies y keyframes adaptativos.
- Presets bajo consumo.
- Procesamiento incremental.

### Dependencia excesiva de cloud

Riesgo: costes, latencia o problemas de privacidad.

Mitigacion:

- Local-first como modo principal.
- Cloud solo por capacidad y con confirmacion.
- Fallbacks locales.
- Registro de datos enviados.

### Integracion fragil con Resolve

Riesgo: diferencias de version, SDK o entorno Python.

Mitigacion:

- Exportadores alternativos.
- Diagnostico en UI.
- Contrato intermedio estable.
- Pruebas no destructivas.

### UI demasiado compleja

Riesgo: demasiada configuracion dificulta empezar.

Mitigacion:

- Modo simple por defecto.
- Modo avanzado por secciones.
- Presets claros.
- Explicaciones cortas junto a controles criticos.

## Decisiones tomadas

- Usar arquitectura local-first hibrida.
- Mantener Resolve como destino/exportador, no como cerebro.
- Hacer que la UI sea el punto central de configuracion.
- Usar contratos intermedios inspeccionables.
- No escribir codigo de producto hasta cerrar esta base documental.

## Decisiones abiertas

- Framework final de UI: PySide6, Tauri/React, Electron o web local.
- Base vectorial inicial: FAISS, Qdrant local u otra.
- Formato principal de intercambio: Resolve API directa, FCPXML u OTIO para MVP.
- Modelo local recomendado por defecto segun hardware objetivo.
- Estrategia de distribucion e instalacion de modelos.
- Alcance exacto del primer preview visual.

## Criterio para decidir UI

Elegir la opcion que permita:

- Arranque simple sin terminal.
- Buen soporte Windows.
- Selectores nativos de archivos.
- Jobs largos con progreso.
- Preview de miniaturas/timeline.
- Empaquetado razonable.
- Integracion limpia con backend Python o motor multimedia.
