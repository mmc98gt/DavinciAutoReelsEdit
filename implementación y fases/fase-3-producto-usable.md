# Fase 3 - Producto Usable

## Objetivo

Convertir el MVP mejorado en una herramienta de uso diario: colas, watch folders, perfiles reutilizables, diagnosticos, historial y exportacion mas fiable.

## Estado

Estado actual: Pendiente.

Depende de Fase 1 estable y de los controles de calidad de Fase 2.

## Resultado esperado

El usuario puede trabajar con varios proyectos y jobs, reutilizar configuraciones, diagnosticar problemas y operar la app de manera repetible.

## Entregables

- Watch folder.
- Cola de trabajos.
- Historial de proyectos.
- Perfiles exportables/importables.
- Diagnostico de modelos y Resolve.
- Presets por plataforma.
- Gestion de errores y reintentos.
- Exportacion directa opcional desde Resolve.
- Reportes de analisis.

## Checklist principal

- [ ] Implementar cola de trabajos persistente.
- [ ] Implementar watch folder.
- [ ] Implementar historial de proyectos.
- [ ] Implementar perfiles reutilizables.
- [ ] Implementar presets por plataforma.
- [ ] Implementar diagnosticos de proveedores.
- [ ] Implementar diagnosticos de Resolve.
- [ ] Implementar reportes de analisis.
- [ ] Implementar reintentos y recuperacion.
- [ ] Optimizar procesamiento incremental.
- [ ] Preparar documentacion de uso.

## Tareas detalladas

### 3.1 Cola de trabajos

Checklist:

- [ ] Crear modelo de job.
- [ ] Persistir estado de job.
- [ ] Permitir pausar/cancelar.
- [ ] Permitir reintentar etapas fallidas.
- [ ] Mostrar progreso por etapa.
- [ ] Mantener logs por job.

Criterio de aceptacion:

- La app puede recuperarse tras cierre sin perder el estado de trabajos.

### 3.2 Watch folder

Checklist:

- [ ] Configurar carpeta vigilada desde UI.
- [ ] Detectar nuevos medios.
- [ ] Definir regla de agrupacion por proyecto.
- [ ] Evitar procesar archivos incompletos.
- [ ] Permitir activar/desactivar por proyecto.
- [ ] Registrar eventos en log.

Criterio de aceptacion:

- Agregar archivos a la carpeta dispara preparacion sin intervencion manual peligrosa.

### 3.3 Historial de proyectos

Checklist:

- [ ] Mostrar proyectos recientes.
- [ ] Mostrar ultimo estado.
- [ ] Permitir duplicar proyecto.
- [ ] Permitir archivar proyecto.
- [ ] Gestionar rutas movidas.

Criterio de aceptacion:

- El usuario puede volver a trabajos anteriores sin buscar archivos manualmente.

### 3.4 Perfiles y presets

Checklist:

- [ ] Guardar perfiles de estilo.
- [ ] Exportar/importar perfiles.
- [ ] Crear presets por plataforma.
- [ ] Crear presets de modelos.
- [ ] Validar compatibilidad de perfiles con version de app.

Criterio de aceptacion:

- Un usuario puede repetir un estilo de montaje en otro proyecto.

### 3.5 Diagnosticos

Checklist:

- [ ] Health check de FFmpeg/herramientas multimedia.
- [ ] Health check de proveedores locales.
- [ ] Health check de APIs cloud configuradas.
- [ ] Health check de Resolve.
- [ ] Mostrar acciones recomendadas.
- [ ] Guardar reporte de diagnostico.

Criterio de aceptacion:

- Un fallo de entorno produce una causa probable y una accion concreta.

### 3.6 Gestion de errores

Checklist:

- [ ] Clasificar errores recuperables/no recuperables.
- [ ] Reintentar etapas idempotentes.
- [ ] Saltar archivos problematicos si el usuario lo permite.
- [ ] Evitar perder trabajo manual.
- [ ] Mostrar resumen de warnings.

Criterio de aceptacion:

- Un error parcial no obliga a reiniciar todo el proyecto.

### 3.7 Reportes de analisis

Checklist:

- [ ] Mostrar cantidad de clips, escenas y segmentos.
- [ ] Mostrar cache hits/misses.
- [ ] Mostrar duracion de cada etapa.
- [ ] Mostrar proveedores usados.
- [ ] Mostrar decisiones de baja confianza.

Criterio de aceptacion:

- El usuario entiende por que un proyecto tardo mucho o tuvo resultados debiles.

### 3.8 Exportacion avanzada

Checklist:

- [ ] Versionar timelines.
- [ ] Permitir exportacion directa opcional.
- [ ] Configurar bins de Resolve.
- [ ] Configurar pistas.
- [ ] Guardar historial de exportaciones.

Criterio de aceptacion:

- Exportar varias versiones no pisa trabajo previo.

## Criterios para cerrar la fase

- [ ] Existen jobs persistentes.
- [ ] Hay diagnosticos accionables.
- [ ] Hay perfiles reutilizables.
- [ ] Hay historial de proyectos.
- [ ] Los errores parciales se recuperan.
- [ ] La app es usable en flujos repetidos.

## Riesgos

- Crear demasiada automatizacion sin confirmaciones.
- Hacer watch folders destructivos o confusos.
- No versionar correctamente perfiles y proyectos.
- Perder trazabilidad al optimizar cache.
