# ADR 0001 - Arquitectura Local-First Hibrida

## Estado

Aceptada.

## Contexto

AutoReelGen necesita analizar audio y video, generar decisiones de edicion y enviar una timeline a DaVinci Resolve. El usuario requiere maxima configuracion desde interfaz, ejecucion simple sin parametros, prioridad para modelos locales y soporte amplio para cambiar modelos o modos de trabajo.

## Decision

El proyecto usara una arquitectura local-first hibrida:

- El pipeline base debe funcionar con modelos y herramientas locales.
- Los proveedores cloud se trataran como capacidades opcionales.
- La UI sera el centro de configuracion.
- Las decisiones de edicion se representaran en un contrato intermedio independiente de Resolve.
- Resolve sera un exportador/ensamblador, no el nucleo inteligente del sistema.

## Consecuencias positivas

- Mayor privacidad.
- Menor coste recurrente.
- Mejor capacidad offline.
- Facilidad para anadir proveedores.
- Depuracion mas simple mediante contratos intermedios.
- Menor acoplamiento con DaVinci Resolve.

## Consecuencias negativas

- Instalacion local mas compleja.
- Rendimiento dependiente del hardware.
- Necesidad de disenar bien el registro de proveedores.
- Mas trabajo inicial para cache, configuracion y diagnosticos.

## Alternativas consideradas

- Cloud-first: acelera prototipo pero contradice privacidad/local-first.
- Plugin interno de Resolve: experiencia integrada, pero mas limitado y costoso para MVP.
- Script CLI puro: rapido de crear, pero contradice la necesidad de UI y ejecucion simple.

## Implicaciones para futuras tareas

- Cualquier implementacion debe empezar por contratos y configuracion.
- Ningun modelo debe quedar hardcodeado como unica opcion.
- La UI debe cubrir el flujo completo antes de optimizar automatizaciones de linea de comandos.
