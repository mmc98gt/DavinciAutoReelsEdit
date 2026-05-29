# Plantilla de Actualizacion de Fase

Usar este formato cuando se cierre una tarea, se modifique una decision o se agregue trabajo nuevo.

## Entrada de avance

```markdown
### YYYY-MM-DD - Titulo breve

Estado: Pendiente | En progreso | Bloqueado | En revision | Completado
Fase: Fase X - Nombre
Tipo: Documentacion | Arquitectura | UI | Backend | Modelos | Resolve | Tests | Infra

Cambios:

- Cambio 1.
- Cambio 2.

Checklist actualizado:

- [x] Tarea completada.
- [ ] Tarea pendiente agregada.

Evidencia:

- Archivo o prueba relevante.
- Resultado de validacion.

Decisiones:

- Decision tomada o pendiente.

Riesgos:

- Riesgo nuevo o mitigacion.
```

## Reglas

- No marcar una tarea como completada sin evidencia.
- Si el cambio toca varias fases, actualizar todas las fases afectadas.
- Si el cambio introduce deuda tecnica, registrarla en la fase y en `backlog-transversal.md`.
- Si una decision cambia arquitectura, actualizar tambien `docs/09-riesgos-decisiones.md` o crear un ADR.
