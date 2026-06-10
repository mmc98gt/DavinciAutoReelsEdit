# AutoReelGen Docs

Esta carpeta contiene la base documental del proyecto AutoReelGen. El objetivo es definir bien el producto antes de escribir codigo: alcance, fases, tareas, arquitectura, contratos de datos, configuracion desde interfaz, estrategia de modelos e integracion con DaVinci Resolve.

## Punto de partida

La idea original esta en [idea.md](../idea.md). La decision base es construir una aplicacion externa que analice audio y video, genere un plan de edicion intermedio y cree una timeline editable en DaVinci Resolve mediante scripting o formatos de intercambio.

## Documentos

- [00-vision-y-alcance.md](00-vision-y-alcance.md): vision, objetivos, no objetivos y principios.
- [01-requisitos.md](01-requisitos.md): requisitos funcionales, no funcionales y restricciones.
- [02-arquitectura.md](02-arquitectura.md): arquitectura logica, modulos y flujo de datos.
- [03-plan-de-implementacion.md](03-plan-de-implementacion.md): fases, entregables y tareas.
- [04-configuracion-ui.md](04-configuracion-ui.md): matriz de configuracion que debe exponerse en la interfaz.
- [05-modelos-proveedores.md](05-modelos-proveedores.md): soporte local, cloud e hibrido para modelos.
- [06-contratos-datos.md](06-contratos-datos.md): contratos internos de proyecto, analisis y decisiones de edicion.
- [07-integracion-resolve.md](07-integracion-resolve.md): estrategia de integracion con DaVinci Resolve.
- [08-validacion-calidad.md](08-validacion-calidad.md): criterios de aceptacion y QA.
- [09-riesgos-decisiones.md](09-riesgos-decisiones.md): riesgos, mitigaciones y decisiones abiertas.
- [10-preparacion-fase-1.md](10-preparacion-fase-1.md): decisiones cerradas para iniciar la Fase 1 sin empezar codigo.
- [adr/0001-arquitectura-local-first-hibrida.md](adr/0001-arquitectura-local-first-hibrida.md): primera decision arquitectonica formal.
- [adr/0002-stack-inicial-fase-1.md](adr/0002-stack-inicial-fase-1.md): stack inicial elegido para el MVP.
- [adr/0003-convenciones-repositorio.md](adr/0003-convenciones-repositorio.md): ramas, commits y seguimiento documental.
- [../implementación y fases/README.md](../implementación%20y%20fases/README.md): seguimiento operativo detallado por fases, tareas y checklists.
- [../implementación y fases/fase-1-5-ui-moderna-ligera.md](../implementación%20y%20fases/fase-1-5-ui-moderna-ligera.md): fase intermedia para rediseñar la UI manteniendo instalacion ligera.

## Reglas de producto

- La aplicacion debe arrancar de forma simple, sin parametros obligatorios de entrada.
- La configuracion debe estar disponible desde la interfaz grafica.
- El sistema debe ser local-first, pero permitir cambiar proveedores, modelos y modos durante la ejecucion cuando sea tecnicamente viable.
- DaVinci Resolve debe actuar como ensamblador de timeline; la inteligencia de analisis y planificacion vive fuera de Resolve.
- La primera meta realista es generar una primera timeline editable, no sustituir al editor humano.
