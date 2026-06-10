# Implementacion y Fases

Esta carpeta es el tablero documental operativo de AutoReelGen. Complementa el plan general de `docs/03-plan-de-implementacion.md` con tareas detalladas, checklists y criterios de cierre por fase.

## Uso

- Antes de implementar cualquier cambio, identificar la fase afectada.
- Durante el trabajo, actualizar el checklist de la fase correspondiente.
- Al cerrar una tarea, anadir evidencia breve: archivos tocados, pruebas realizadas y decisiones tomadas.
- Si aparece trabajo nuevo, agregarlo a la fase adecuada o al backlog transversal.
- Si cambia el alcance de una fase, actualizar tambien `docs/03-plan-de-implementacion.md` cuando el cambio afecte el roadmap principal.

## Fases

| Fase | Documento | Estado inicial | Objetivo |
| --- | --- | --- | --- |
| Fase 0 | [fase-0-base-del-proyecto.md](fase-0-base-del-proyecto.md) | Completado | Dejar cerrada la base antes de programar |
| Fase 1 | [fase-1-mvp-local-funcional.md](fase-1-mvp-local-funcional.md) | MVP inicial implementado | Generar una timeline basica desde UI |
| Fase 1.5 | [fase-1-5-ui-moderna-ligera.md](fase-1-5-ui-moderna-ligera.md) | Pendiente | Mejorar la UI con stack moderno, bonito y ligero |
| Fase 2 | [fase-2-calidad-de-montaje.md](fase-2-calidad-de-montaje.md) | Pendiente | Mejorar seleccion, ritmo y control |
| Fase 3 | [fase-3-producto-usable.md](fase-3-producto-usable.md) | Pendiente | Convertir el MVP en herramienta diaria |
| Fase 4 | [fase-4-asistente-avanzado.md](fase-4-asistente-avanzado.md) | Pendiente | Permitir direccion creativa iterativa |
| Backlog | [backlog-transversal.md](backlog-transversal.md) | Vivo | Registrar trabajo transversal |

## Estados permitidos

- `Pendiente`: no iniciado.
- `En progreso`: se esta trabajando activamente.
- `Bloqueado`: necesita decision, dependencia o informacion externa.
- `En revision`: implementado o documentado, pendiente de validacion.
- `Completado`: cumple criterios de aceptacion y tiene evidencia.

## Regla de actualizacion autonoma

Cada vez que se modifique documentacion, arquitectura, configuracion, UI, proveedores, contratos, integracion con Resolve, tests o codigo futuro, el agente debe:

1. Buscar la fase afectada.
2. Actualizar checkboxes y notas en el archivo de fase.
3. Registrar tareas nuevas si surgen durante el trabajo.
4. Mantener `estado-global.md` sincronizado.
5. Actualizar la skill local si cambia el proceso de trabajo.

## Documentos de soporte

- [estado-global.md](estado-global.md): resumen vivo del avance por fase.
- [plantilla-actualizacion-fase.md](plantilla-actualizacion-fase.md): formato para registrar avances.
