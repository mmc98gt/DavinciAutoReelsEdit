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

### Credenciales en proyecto local

Riesgo: guardar API keys dentro de la configuracion local del proyecto puede exponer secretos si el usuario comparte la carpeta.

Mitigacion:

- Mostrar la API key como campo password en UI.
- Mantener el guardado local y no enviarla salvo politica cloud/hibrida explicita.
- Evaluar llavero del sistema o variables de entorno en Fase 3.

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

### UI pobre o demasiado tecnica

Riesgo: el MVP funciona, pero la interfaz parece un prototipo y reduce la confianza del usuario.

Mitigacion:

- Crear una fase intermedia especifica de UI.
- Priorizar flujo guiado, preview visual y estados claros.
- Usar un stack moderno pero ligero.
- Evitar dependencias obligatorias de Node/npm para correr la app.

## Decisiones tomadas

- Usar arquitectura local-first hibrida.
- Mantener Resolve como destino/exportador, no como cerebro.
- Hacer que la UI sea el punto central de configuracion.
- Usar contratos intermedios inspeccionables.
- No escribir codigo de producto hasta cerrar esta base documental.
- Mantener `AutoReelGen` como nombre interno del producto y `DavinciAutoReelsEdit` como nombre de repositorio.
- Usar Python 3.12, FastAPI local y React + TypeScript como stack inicial de Fase 1.
- Usar SQLite, cache local en filesystem y JSON exportable como base de persistencia/contratos.
- Usar FAISS local como primera base vectorial.
- Priorizar Resolve API como salida del MVP, con JSON obligatorio y FCPXML/OTIO como fallback.
- Mantener `master` como rama principal por ahora.
- Usar commits imperativos cortos con prefijos opcionales como `docs:`, `feat:`, `test:` o `fix:`.
- Crear Fase 1.5 para rediseñar la UI manteniendo instalacion ligera.
- Mantener la UI de Fase 1.5 como web local con ES modules, sin Node/npm ni bundler obligatorio.
- Permitir configurar modelos, endpoint y API key desde UI avanzada de proyecto.

## Decisiones aplazadas no bloqueantes

- Modelo VLM local definitivo para captions avanzados.
- Estrategia final de distribucion e instalacion de modelos.
- Instalador final de escritorio.
- Soporte macOS/Linux.
- Renombrar `master` a `main` si se decide estandarizar el repositorio.
- Evaluar Qdrant local en fases posteriores si FAISS se queda corto.
- Alcance visual avanzado del preview despues del MVP auditable.
- Adoptar TypeScript/build frontend solo como ruta opcional futura si el coste de mantenimiento lo justifica.
- Mover API keys a keychain/credential store en una fase posterior.

## Decisiones cerradas para Fase 1

Ver tambien `docs/10-preparacion-fase-1.md`, `docs/adr/0002-stack-inicial-fase-1.md` y `docs/adr/0003-convenciones-repositorio.md`.

| Area | Decision | Estado |
| --- | --- | --- |
| Nombre | `AutoReelGen` interno, `DavinciAutoReelsEdit` repo | Cerrada |
| UI/backend | FastAPI local + React/TypeScript | Cerrada |
| Lenguaje motor | Python 3.12 | Cerrada |
| Persistencia | SQLite + cache filesystem + JSON | Cerrada |
| Vector search | FAISS inicial | Cerrada |
| Exportacion | JSON obligatorio, Resolve API prioritaria, FCPXML/OTIO fallback | Cerrada |
| Rama principal | Mantener `master` | Cerrada |
| Commits | Imperativos cortos con prefijos opcionales | Cerrada |

## Criterio para decidir UI

Elegir la opcion que permita:

- Arranque simple sin terminal.
- Buen soporte Windows.
- Selectores nativos de archivos.
- Jobs largos con progreso.
- Preview de miniaturas/timeline.
- Empaquetado razonable.
- Integracion limpia con backend Python o motor multimedia.
