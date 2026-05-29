---
name: autoreelgen-project
description: "Use when working on the AutoReelGen project: planning features, updating documentation, refining architecture, defining UI-configurable workflows, choosing local/cloud/hybrid model providers, designing DaVinci Resolve integration, preparing implementation tasks, or changing code. This skill enforces phase tracking in `implementación y fases/`: detect the affected phase, update its markdown checklist/status/evidence autonomously, keep the global phase status synchronized, and preserve the constraints that the app runs without required CLI parameters, exposes maximum configuration through the GUI, prefers local models first, and keeps providers swappable at runtime where feasible."
---

# AutoReelGen Project

## Overview

Use this skill to keep AutoReelGen work aligned with the product foundation in `docs/`. Treat the project as a local-first, GUI-configurable video editing assistant that generates inspectable edit decisions before exporting to DaVinci Resolve or interchange formats.

## Core Rules

- Do not start by writing product code when the user asks for planning, architecture, requirements, or documentation.
- Preserve the requirement that normal usage starts without required command-line parameters.
- Push all important behavior into UI-configurable settings: models, providers, style, scoring, cache, Resolve, export targets, privacy and fallbacks.
- Prefer local models and local processing by default, but design provider interfaces so cloud and hybrid modes can be selected from the UI.
- Keep DaVinci Resolve integration behind an export layer. Do not put planning intelligence inside Resolve scripts.
- Use explicit intermediate contracts for audio analysis, visual analysis and edit decisions.
- Keep generated timelines editable and traceable; each decision should have a reason and confidence.
- Maintain phase tracking autonomously whenever documentation, code, tests, architecture or configuration changes.

## Documentation Map

Start with `references/project-context.md` for a compact project brief. Then load only the relevant file from `docs/`:

- Product scope: `docs/00-vision-y-alcance.md`
- Requirements: `docs/01-requisitos.md`
- Architecture: `docs/02-arquitectura.md`
- Implementation phases and tasks: `docs/03-plan-de-implementacion.md`
- GUI configuration matrix: `docs/04-configuracion-ui.md`
- Model/provider strategy: `docs/05-modelos-proveedores.md`
- Data contracts: `docs/06-contratos-datos.md`
- Resolve integration: `docs/07-integracion-resolve.md`
- Quality validation: `docs/08-validacion-calidad.md`
- Risks and open decisions: `docs/09-riesgos-decisiones.md`
- Phase 1 preparation decisions: `docs/10-preparacion-fase-1.md`
- Architecture decision record: `docs/adr/0001-arquitectura-local-first-hibrida.md`
- Initial MVP stack decision: `docs/adr/0002-stack-inicial-fase-1.md`
- Repository conventions: `docs/adr/0003-convenciones-repositorio.md`
- Operational phase tracking: `implementación y fases/README.md`
- Global phase status: `implementación y fases/estado-global.md`
- Phase update template: `implementación y fases/plantilla-actualizacion-fase.md`

## Workflow

1. Read the user request and identify whether it affects product scope, UI, architecture, models, Resolve, contracts or roadmap.
2. Load `references/project-context.md` and the smallest set of docs needed for the task.
3. Check the request against the core rules above.
4. Detect the affected phase using `implementación y fases/README.md` and the phase files.
5. If changing plans or docs, update the relevant document directly and keep wording actionable.
6. If preparing implementation tasks, map work to the phases in `docs/03-plan-de-implementacion.md` and the detailed phase markdown.
7. If proposing architecture, preserve provider swappability, local-first operation and contract-first boundaries.
8. If touching future code, prefer narrow modules matching `docs/02-arquitectura.md` and avoid hardcoded providers.
9. Before finishing, update the relevant phase file, `estado-global.md`, and any affected backlog entry with checkboxes, evidence and new risks.

## Phase Tracking Rules

- Treat `implementación y fases/` as the operational source of truth for progress.
- On every future change, identify one primary phase and any secondary phases.
- Update the phase status when work starts, blocks, enters review or completes.
- Mark checkboxes only when there is evidence in files, tests, docs or command output.
- Add new tasks discovered during implementation to the correct phase instead of leaving them only in the final answer.
- Use `backlog-transversal.md` for work that crosses phases or should not block the current phase.
- Keep `estado-global.md` synchronized with phase files after meaningful changes.
- If a code change affects contracts, providers, UI configuration or Resolve behavior, update the corresponding docs and phase checklist in the same turn.

## Planning Standards

- Use Spanish for project documentation unless the user requests another language.
- Keep project documents focused on decisions, requirements and tasks; avoid marketing copy.
- Mark uncertain items as open decisions instead of hiding assumptions.
- Separate MVP requirements from later product features.
- Make every phase produce a testable deliverable.
- Treat UI configuration as a first-class feature, not a later settings page.
- Keep phase markdown in Spanish and use checkbox lists for actionable work.

## Implementation Guardrails

When implementation is explicitly requested in a later turn:

- Start with project/configuration/contracts before model-heavy features.
- Keep provider integrations behind capability interfaces.
- Store cache metadata with file hash, provider, model and parameters.
- Keep Resolve export optional and non-destructive.
- Add tests around contracts, planner behavior and provider selection before broad UI polish.
- After implementation changes, record evidence in the affected phase file before final response.
