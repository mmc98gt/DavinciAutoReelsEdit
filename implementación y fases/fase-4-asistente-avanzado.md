# Fase 4 - Asistente Avanzado

## Objetivo

Agregar una capa de direccion creativa iterativa sobre un producto ya usable: comandos naturales, reranking avanzado, subtitulos, titulos, b-roll conceptual y plantillas.

## Estado

Estado actual: Pendiente.

No debe adelantarse antes de tener un planner estable, preview confiable y regeneracion parcial segura.

## Resultado esperado

El usuario puede pedir cambios creativos de alto nivel y la app modifica la propuesta sin romper configuracion, cache ni decisiones manuales.

## Entregables

- Comandos naturales de ajuste.
- Historial de iteraciones creativas.
- Reranking avanzado local/cloud.
- Subtitulos automaticos.
- Titulos basicos o Text+.
- B-roll conceptual.
- Plantillas de estilo o marca.
- Evaluacion automatica de coherencia narrativa.

## Checklist principal

- [ ] Definir modelo de instrucciones creativas.
- [ ] Implementar capa de comandos naturales.
- [ ] Implementar historial de iteraciones.
- [ ] Implementar reranking avanzado.
- [ ] Implementar subtitulos.
- [ ] Implementar titulos basicos.
- [ ] Implementar plantillas.
- [ ] Implementar b-roll conceptual.
- [ ] Implementar evaluacion narrativa.
- [ ] Implementar controles de privacidad para prompts y medios.
- [ ] Ampliar tests de regresion.

## Tareas detalladas

### 4.1 Comandos naturales

Checklist:

- [ ] Definir intenciones soportadas: mas rapido, mas lento, mas epico, mas caras, menos repeticion.
- [ ] Mapear intenciones a parametros concretos.
- [ ] Mostrar cambios propuestos antes de aplicar.
- [ ] Respetar clips bloqueados.
- [ ] Registrar instruccion y resultado.

Criterio de aceptacion:

- Un comando natural produce cambios explicables y reversibles.

### 4.2 Historial de iteraciones

Checklist:

- [ ] Guardar version de cada plan.
- [ ] Comparar versiones.
- [ ] Restaurar version anterior.
- [ ] Etiquetar iteraciones.
- [ ] Mostrar que parametros cambiaron.

Criterio de aceptacion:

- El usuario puede experimentar sin perder una version buena.

### 4.3 Reranking avanzado

Checklist:

- [ ] Crear interfaz de reranker por capacidad.
- [ ] Soportar LLM local.
- [ ] Soportar LLM cloud opcional.
- [ ] Limitar datos enviados segun privacidad.
- [ ] Registrar explicacion de reranking.
- [ ] Comparar con ranking base.

Criterio de aceptacion:

- El reranking mejora decisiones dificiles sin convertirse en dependencia obligatoria.

### 4.4 Subtitulos

Checklist:

- [ ] Generar subtitulos desde `AudioAnalysis`.
- [ ] Ajustar timestamps.
- [ ] Permitir estilos desde UI.
- [ ] Exportar como archivo o insertar en Resolve si procede.
- [ ] Permitir activar/desactivar por proyecto.

Criterio de aceptacion:

- Los subtitulos son editables y no bloquean la timeline base.

### 4.5 Titulos y plantillas

Checklist:

- [ ] Definir tipos de titulos basicos.
- [ ] Crear presets de estilo.
- [ ] Permitir configuracion desde UI.
- [ ] Evitar acoplar plantillas a un unico formato.
- [ ] Exportar instrucciones de titulos en contrato intermedio.

Criterio de aceptacion:

- La app puede agregar elementos de texto sin ocultar la edicion manual.

### 4.6 B-roll conceptual

Checklist:

- [ ] Detectar frases abstractas.
- [ ] Generar consultas visuales alternativas.
- [ ] Buscar escenas simbolicas.
- [ ] Mostrar razon conceptual.
- [ ] Permitir desactivar este comportamiento.

Criterio de aceptacion:

- Frases abstractas reciben candidatos utiles sin forzar elecciones raras.

### 4.7 Evaluacion narrativa

Checklist:

- [ ] Detectar segmentos debiles.
- [ ] Detectar falta de variedad.
- [ ] Detectar ritmo incoherente.
- [ ] Proponer mejoras.
- [ ] Integrar reporte en preview.

Criterio de aceptacion:

- La app no solo genera, tambien explica donde el montaje puede mejorar.

## Criterios para cerrar la fase

- [ ] Comandos naturales son reversibles.
- [ ] Historial de iteraciones funciona.
- [ ] Reranking avanzado es opcional.
- [ ] Subtitulos/titulos no rompen la timeline base.
- [ ] Plantillas son configurables.
- [ ] Privacidad de prompts y medios esta controlada.

## Riesgos

- Convertir instrucciones naturales en comportamiento impredecible.
- Depender demasiado de LLM cloud.
- Romper decisiones manuales en iteraciones.
- Agregar elementos visuales dificiles de editar en Resolve.
