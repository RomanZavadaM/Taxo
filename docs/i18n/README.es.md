# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), 8 archivos canónicos, fuente exacta del producto `2aed24532792c5c94a6a235ab69961891f1e30da`, prerelease=false, GitHub Latest. START exact-source pasó 1839/1839; Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron.

**Current Test:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), 8 archivos canónicos, fuente exacta del producto `10ee33ff66d8f79757ab40291ea7f709951421bb`, prerelease=true, draft=false. START 1876/1876, Windows, Windows 7, macOS Intel/ARM y Defender/integridad de Windows/Win7 pasaron; publisher #47074674630 terminó correctamente. Stable/Latest sigue siendo v10.27-r1.

**Stable / Latest ahora es v10.27-r1.** La Stable anterior v10.26-r4 se conserva como punto de retorno inmutable.

## Cambios de r4

r4 refuerza **Órdenes → Participantes / Vehículos**. Antes de guardar un rol o una nota, Taxo vuelve a comprobar la orden activa. Si la selección del registro cambió mientras el diálogo de edición seguía abierto, el diálogo antiguo rechaza la escritura, conserva la fila original y pide volver a abrir la edición. La regresión existente ya cubre añadir/buscar/editar/eliminar/reabrir/preview/DOCX/PDF/JPG y backup→restore. Issue #553 permanece abierto hasta la aceptación manual del propietario.

## Cambios de r1

r1 realiza una extracción sin cambiar el comportamiento: `waybill_date_range_label` y `waybill_time_label` se movieron de `main.py` a `src/taxo/waybill_datetime.py`. `main.py` bajó de 15.617 a 15.597 líneas. Los nombres `main.<function>` existentes siguen disponibles mediante import/re-export.

r1 no cambia el esquema de base de datos, plan/real, almacenamiento ni datos de usuario. La extracción previa r10 del odómetro/kilometraje permanece en `src/taxo/waybill_odometer.py`; el catálogo de documentos y las funciones source-owned siguen sin cambios.

## Idiomas

Taxo 10.27-r4 ofrece la interfaz de la aplicación en **ucraniano, inglés, alemán, español, francés, coreano, japonés y chino simplificado**. El selector de idioma está en el menú de la aplicación; la elección se guarda y se aplica después de reiniciar Taxo.

El ucraniano sigue siendo el idioma canónico de los valores de negocio almacenados. La localización solo afecta a la presentación: no reescribe valores de SQLite, datos plan/real ni archivos del usuario. Los instaladores de Windows y Windows 7 admiten los mismos ocho idiomas. La documentación actual de usuario y administración se mantiene en todos los idiomas del proyecto.

## Descargas — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

[Documentación en español](es/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
