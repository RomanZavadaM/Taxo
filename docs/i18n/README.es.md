# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `2aed24532792c5c94a6a235ab69961891f1e30da`. START exact-source pasó 1839/1839; Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; publisher #46648148140 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** r1 es el segundo paso Test exclusivamente de arquitectura de Issue #290; los enlaces Stable siguen apuntando a r4.

## Cambios de r1

r1 realiza una extracción sin cambiar el comportamiento: `waybill_date_range_label` y `waybill_time_label` se movieron de `main.py` a `src/taxo/waybill_datetime.py`. `main.py` bajó de 15.617 a 15.597 líneas. Los nombres `main.<function>` existentes siguen disponibles mediante import/re-export.

r1 no cambia el esquema de base de datos, plan/real, almacenamiento ni datos de usuario. La extracción previa r10 del odómetro/kilometraje permanece en `src/taxo/waybill_odometer.py`; el catálogo de documentos y las funciones source-owned siguen sin cambios.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
