# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, mantenimiento, informes y copias de seguridad.

## Versión actual

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8 archivos, fuente exacta del producto `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test: [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).** 8 archivos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=true. r4 restaura la asignación TCC flexible many-to-many: un empleado puede estar asignado a varios vehículos; un vehículo propio/de balance puede tener 0/1/varios empleados TCC y, sin empleado, permanece en el informe/PDF/XLSX con los campos de trabajador vacíos. La ausencia de trabajador no bloquea la exportación. Issue #710 sigue abierto para la aceptación manual. Test anterior / rollback: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).

10.26-r2 mantiene separada la asignación TCC empleado↔vehículo de la asignación operativa del conductor. La vigencia y la nota de una asignación TCC existente ahora pueden modificarse mediante **«Editar…»** o doble clic sin eliminar y volver a añadir; los períodos solapados siguen bloqueados.

## Descargas

Stable: [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## Datos y documentación

Guarde bases de datos y documentos en una carpeta de trabajo separada y haga una copia antes de actualizar. [Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md).

El desarrollo comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
