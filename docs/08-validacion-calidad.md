# Validacion y Calidad

## Objetivo de calidad

El producto debe generar una primera timeline util, editable y trazable. La calidad se mide por ahorro de tiempo y facilidad de correccion, no por perfeccion absoluta.

## Metricas de MVP

- Tiempo hasta primera timeline.
- Porcentaje de segmentos con clip visualmente razonable.
- Numero de correcciones manuales necesarias.
- Reutilizacion efectiva de cache.
- Errores recuperables sin cerrar la app.
- Tiempo de exportacion a Resolve.

## Checklist de aceptacion por ejecucion

- El audio principal coincide con la duracion de la timeline.
- Cada segmento de audio tiene al menos una decision de video o una razon de ausencia.
- No hay solapes incoherentes en la misma pista.
- Los rangos de fuente estan dentro de la duracion real del clip.
- Las duraciones respetan min/max salvo excepcion documentada.
- No se repite el mismo bruto de forma excesiva.
- Las decisiones incluyen `reason` y `confidence`.
- La exportacion no modifica timelines existentes sin confirmacion.

## Validacion de UI

- La app abre sin parametros.
- El flujo basico cabe en una pantalla o wizard claro.
- La configuracion avanzada no bloquea el uso basico.
- Los errores dicen que paso y que puede hacer el usuario.
- El usuario puede cambiar proveedor/modelo desde UI.
- El modo local-only impide llamadas externas.

## Validacion de modelos

- Health check por proveedor.
- Prueba corta por capacidad.
- Registro de version/modelo en cada artefacto.
- Comparacion de resultados al cambiar modelo.
- Confirmacion antes de subir medios a cloud.

## Validacion de Resolve

- Detectar Resolve abierto.
- Detectar proyecto activo.
- Crear timeline de prueba no destructiva.
- Importar medios de muestra.
- Anadir marcador de prueba.
- Reportar warnings de FPS, duracion o ruta.

## Pruebas documentales recomendadas

- Proyecto minimo: 1 audio y 3 clips.
- Proyecto tipico: 1 audio y 30 clips.
- Proyecto grande: 1 audio y 200 clips con cache.
- Sin Resolve abierto.
- Sin red en modo local.
- Fallo de proveedor cloud.
- Cambio de modelo tras analisis parcial.
- Regeneracion de un unico segmento.
