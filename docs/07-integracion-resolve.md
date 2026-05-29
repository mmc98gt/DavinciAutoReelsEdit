# Integracion con DaVinci Resolve

## Estrategia

La integracion con Resolve debe estar desacoplada del planificador. AutoReelGen genera un `EditDecisionPlan` y despues un exportador lo transforma al destino elegido.

## Destinos soportados

1. Resolve API directa: mejor experiencia cuando Resolve esta abierto.
2. FCPXML: salida portable para importar.
3. OTIO: formato editorial intermedio para workflows avanzados.
4. JSON: depuracion, auditoria y pruebas.

## Flujo Resolve API

1. Detectar si Resolve esta abierto y la API esta disponible.
2. Validar proyecto activo o permitir elegir destino desde UI.
3. Importar medios necesarios al Media Pool.
4. Crear timeline con nombre versionado.
5. Asegurar pistas de audio/video.
6. Insertar audio principal.
7. Insertar rangos de video con `source_in`, `source_out` y `record_in`.
8. Anadir marcadores con razon/confianza.
9. Abrir la pagina de edicion.
10. Guardar resultado y warnings.

## Reglas de UI

- El usuario debe ver si Resolve esta disponible antes de exportar.
- Si Resolve no esta abierto, ofrecer exportar FCPXML/OTIO/JSON.
- Las rutas de scripts o SDK deben configurarse desde UI.
- La seleccion de pistas debe ser configurable.
- La app debe poder versionar timelines para no sobrescribir trabajo.

## Configuracion Resolve

- Modo de conexion: automatico, path manual, solo archivo.
- Nombre de timeline: patron configurable.
- Pista de voz principal.
- Pista de musica opcional.
- Pista de video base.
- Pista de overlays/titulos.
- Crear marcadores: si/no.
- Color de marcadores por confianza.
- Importar medios en bin especifico.
- Crear bins por proyecto, fecha o tipo.

## Fallos esperados

- Resolve no esta abierto.
- No hay proyecto activo.
- La API no esta instalada en el entorno Python.
- Algun medio no se puede importar.
- FPS o timecode no coincide.
- Timeline ya existe.
- Path con caracteres problematicos.

## Mitigacion

- Mostrar diagnostico claro en UI.
- Permitir reintentar tras abrir Resolve.
- Permitir exportacion alternativa.
- Guardar siempre el `EditDecisionPlan`.
- No borrar ni sobrescribir timelines sin confirmacion.
