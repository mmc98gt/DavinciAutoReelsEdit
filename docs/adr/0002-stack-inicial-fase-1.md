# ADR 0002 - Stack Inicial para Fase 1

## Estado

Aceptada.

## Contexto

La Fase 1 necesita iniciar implementacion con una base tecnica clara, manteniendo las restricciones de AutoReelGen: app usable sin parametros, configuracion por UI, local-first, proveedores intercambiables y salida editable para Resolve.

## Decision

Usar para el MVP:

- Python 3.12 como lenguaje principal del motor local.
- FastAPI como backend local y frontera entre UI, jobs, contratos y servicios.
- React + TypeScript como frontend cuando se implemente UI.
- SQLite para proyectos, jobs, configuracion y metadatos.
- Cache local en filesystem para miniaturas, keyframes, indices y artefactos pesados.
- FAISS como indice vectorial inicial.
- JSON como contrato exportable obligatorio.
- Resolve API como salida prioritaria, con FCPXML/OTIO como fallback documentado.

## Consecuencias positivas

- Encaja con el ecosistema multimedia y ML local.
- Permite una UI rica sin convertir la CLI en producto.
- Facilita tests por contratos y proveedores falsos.
- Mantiene separacion entre backend, UI, planner y exportadores.

## Consecuencias negativas

- Requiere coordinar backend y frontend.
- Tauri/packaging queda como decision posterior.
- React introduce toolchain frontend que debera gestionarse.

## Alternativas consideradas

- PySide6 puro: simplifica empaquetado Python, pero limita una UI web rica y reutilizable.
- Electron: buena UI, pero mas pesado.
- CLI primero: rapido, pero contradice el requisito central de interfaz grafica.

## Implicaciones

- Fase 1 debe empezar por contratos, proyecto, backend local y UI minima.
- El arranque final no debe exigir argumentos.
- Los comandos de desarrollo no deben convertirse en interfaz principal.
