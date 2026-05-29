# ADR 0003 - Convenciones de Repositorio

## Estado

Aceptada.

## Contexto

El repositorio ya fue inicializado y subido a GitHub con rama `master`. Antes de iniciar Fase 1 conviene fijar reglas minimas de rama, commits y seguimiento documental.

## Decision

- Mantener `master` como rama principal por ahora.
- Usar commits imperativos cortos en ingles.
- Usar prefijos cuando aporten claridad: `docs:`, `feat:`, `fix:`, `test:`, `refactor:`, `chore:`.
- Actualizar `implementacion y fases` en el mismo cambio cuando una tarea avance o cambie.
- No iniciar codigo de producto sin asociarlo a una fase.

## Consecuencias positivas

- Evita trabajo administrativo antes del MVP.
- Mantiene trazabilidad entre commits y fases.
- Facilita revisar que el proyecto no avance sin documentacion actualizada.

## Consecuencias negativas

- `master` puede no coincidir con convenciones modernas.
- Si se renombra a `main`, habra que actualizar remoto y documentacion.

## Decision aplazada

Renombrar `master` a `main` solo si se decide estandarizar el repositorio antes de abrir colaboracion externa.
