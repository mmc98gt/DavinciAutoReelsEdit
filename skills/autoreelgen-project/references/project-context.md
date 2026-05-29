# AutoReelGen Project Context

AutoReelGen is a local-first GUI application for automatic reel/timeline assembly. It takes raw clips and a main audio track, analyzes both, creates an inspectable edit decision plan and exports an editable timeline to DaVinci Resolve or interchange formats.

## Non-negotiable constraints

- Normal usage must start without required CLI arguments.
- Maximum configuration must be available through the GUI.
- Local models and local processing are the priority.
- Cloud providers are allowed only as configurable alternatives or fallbacks.
- Providers and models must be swappable by capability, preferably at runtime when no active job would be invalidated.
- DaVinci Resolve is an export/assembly target, not the intelligence layer.
- Intermediate contracts must remain inspectable for debugging and regeneration.
- Phase markdown in `implementación y fases/` must be updated autonomously whenever work changes documentation, architecture, code, tests, UI, providers or Resolve behavior.

## Current documentation

- `docs/README.md` gives the documentation index.
- `docs/00-vision-y-alcance.md` defines product scope.
- `docs/01-requisitos.md` defines requirements and constraints.
- `docs/02-arquitectura.md` defines module boundaries.
- `docs/03-plan-de-implementacion.md` defines phases and tasks.
- `docs/04-configuracion-ui.md` defines UI-exposed configuration.
- `docs/05-modelos-proveedores.md` defines provider strategy.
- `docs/06-contratos-datos.md` defines data contracts.
- `docs/07-integracion-resolve.md` defines Resolve integration.
- `docs/08-validacion-calidad.md` defines acceptance and QA.
- `docs/09-riesgos-decisiones.md` tracks risks and open decisions.
- `docs/10-preparacion-fase-1.md` closes the decisions required before starting Phase 1.
- `docs/adr/0002-stack-inicial-fase-1.md` records the initial MVP stack.
- `docs/adr/0003-convenciones-repositorio.md` records branch, commit and phase-tracking conventions.
- `implementación y fases/` tracks detailed phase tasks, checklists, status and evidence.

## Preferred direction

Build an external app first. Use Python-friendly media processing and AI orchestration internally, expose everything through a desktop/local UI, and export through Resolve API, FCPXML, OTIO or JSON.
