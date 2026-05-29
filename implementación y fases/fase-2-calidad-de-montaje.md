# Fase 2 - Calidad de Montaje

## Objetivo

Mejorar la calidad de seleccion visual, ritmo, diversidad y control manual despues de que el MVP funcione de extremo a extremo.

## Estado

Estado actual: Pendiente.

Depende de contratos estables, cache funcional y preview basico de Fase 1.

## Resultado esperado

El usuario obtiene una timeline mas coherente, con mejores clips, mejor ritmo y capacidad real de ajustar decisiones sin rehacer todo el proyecto.

## Entregables

- Scoring visual configurable.
- Deteccion de movimiento, caras, nitidez, estabilidad y duracion util.
- Captions visuales mejores.
- Alternativas por segmento.
- Bloqueo y reemplazo manual.
- Regeneracion parcial.
- Deteccion de beats para musica.
- Marcadores enriquecidos en Resolve.

## Checklist principal

- [ ] Expandir scores visuales.
- [ ] Mejorar captions y tags.
- [ ] Implementar matriz de pesos configurable.
- [ ] Implementar diversidad entre clips.
- [ ] Implementar alternativas por segmento.
- [ ] Implementar bloqueo manual.
- [ ] Implementar reemplazo manual.
- [ ] Implementar regeneracion parcial.
- [ ] Implementar beat detection.
- [ ] Mejorar marcadores de Resolve.
- [ ] Ampliar tests de planner y scoring.
- [ ] Actualizar documentacion de contratos si cambian.

## Tareas detalladas

### 2.1 Scoring visual

Checklist:

- [ ] Calcular nitidez.
- [ ] Calcular exposicion aproximada.
- [ ] Calcular movimiento.
- [ ] Calcular estabilidad.
- [ ] Detectar presencia de caras/personas si hay proveedor disponible.
- [ ] Normalizar scores entre 0 y 1.
- [ ] Guardar version de algoritmo en cache.

Criterio de aceptacion:

- El planner puede ponderar calidad tecnica sin depender solo de similitud semantica.

### 2.2 Captions y tags

Checklist:

- [ ] Seleccionar proveedor local de captions.
- [ ] Permitir proveedor cloud opcional.
- [ ] Generar captions por escena.
- [ ] Extraer tags normalizados.
- [ ] Registrar modelo/proveedor usado.
- [ ] Permitir reanalizar captions al cambiar modelo.

Criterio de aceptacion:

- La UI muestra descripciones utiles y el matching mejora en frases abstractas.

### 2.3 Matriz de pesos configurable

Checklist:

- [ ] Exponer pesos en UI avanzada.
- [ ] Incluir semantica texto-visual.
- [ ] Incluir keywords/tags.
- [ ] Incluir calidad tecnica.
- [ ] Incluir movimiento.
- [ ] Incluir diversidad.
- [ ] Incluir ajuste de duracion.
- [ ] Guardar pesos por perfil de estilo.

Criterio de aceptacion:

- Cambiar un perfil de estilo cambia el ranking de candidatos de forma visible.

### 2.4 Diversidad y continuidad

Checklist:

- [ ] Penalizar repeticion de mismo bruto.
- [ ] Penalizar repeticion de misma escena.
- [ ] Permitir repeticion si el usuario lo autoriza.
- [ ] Evitar saltos incoherentes de duracion.
- [ ] Registrar razon de penalizaciones.

Criterio de aceptacion:

- El montaje evita secuencias monotomas sin bloquear decisiones validas.

### 2.5 Alternativas por segmento

Checklist:

- [ ] Guardar top N candidatos.
- [ ] Mostrar alternativas con miniatura, score y razon.
- [ ] Permitir reemplazar clip elegido.
- [ ] Mantener historial de reemplazos.
- [ ] Recalcular conflictos tras reemplazo.

Criterio de aceptacion:

- El usuario puede corregir una mala decision sin regenerar todo.

### 2.6 Regeneracion parcial

Checklist:

- [ ] Regenerar un segmento.
- [ ] Regenerar un rango de segmentos.
- [ ] Respetar clips bloqueados.
- [ ] Respetar overrides manuales.
- [ ] Mostrar diferencias antes de aplicar.

Criterio de aceptacion:

- La regeneracion no destruye trabajo manual previo.

### 2.7 Ritmo y beats

Checklist:

- [ ] Detectar beats en musica opcional.
- [ ] Detectar pausas en voz.
- [ ] Permitir modo cortes por frase.
- [ ] Permitir modo cortes por beat.
- [ ] Permitir modo hibrido.
- [ ] Visualizar puntos de corte sugeridos.

Criterio de aceptacion:

- Un montaje con musica puede sincronizar cortes sin romper la voz principal.

### 2.8 Marcadores enriquecidos

Checklist:

- [ ] Exportar marcadores por segmento.
- [ ] Incluir razon de seleccion.
- [ ] Incluir confianza.
- [ ] Colorear por confianza o tipo.
- [ ] Anadir warnings si una decision es debil.

Criterio de aceptacion:

- En Resolve se puede entender por que cada clip fue colocado.

## Criterios para cerrar la fase

- [ ] El scoring es configurable desde UI.
- [ ] Existen alternativas por segmento.
- [ ] Bloqueo y reemplazo manual funcionan.
- [ ] Regeneracion parcial respeta cambios manuales.
- [ ] Los marcadores explican decisiones.
- [ ] Tests cubren scoring, diversidad y regeneracion.

## Riesgos

- Hacer el scoring opaco.
- Introducir demasiados controles sin presets claros.
- Invalidar cache sin explicacion.
- Crear regeneraciones que rompan trabajo manual.
