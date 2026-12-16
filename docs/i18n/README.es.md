# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

## Descargar · 10.29-r9

[Windows x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows_x64_Portable.zip) · [Windows x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows_x64.exe) · [Windows 7 x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows7_x64_Portable.zip) · [Windows 7 x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows7_x64.exe) · [macOS Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_arm64_Portable.zip) · [macOS Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_x86_64_Portable.zip) · [START](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_START.zip) · [SHA-256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/SHA256SUMS_v10_29_r9.txt)

En Windows, extraiga todo el ZIP portátil en otra carpeta y ejecute Taxo.exe. Windows 7 tiene su propia versión. En Mac elija arm64 para Apple Silicon o x86_64 para Intel.

Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

## Taxo 10.29-r9

En el informe de documentos de vehículos, elija PDF o Excel y guarde. «Abrir último» recupera el último archivo guardado correctamente en esta ventana. Cambiar el formato o cancelar el guardado mantiene esa referencia.

Desplácese por la vista previa de la orden. Los controles para crear, imprimir y cerrar siguen disponibles. Solo se pueden editar las órdenes que admiten cambios.

Al cerrar o cancelar una ruta, un formulario de mantenimiento o reparación o un intervalo del tacógrafo con cambios, elija No para seguir editando o Sí para descartarlos.

## Idiomas

Taxo 10.27-r4 ofrece la interfaz de la aplicación en **ucraniano, inglés, alemán, español, francés, coreano, japonés y chino simplificado**. El selector de idioma está en el menú de la aplicación; la elección se guarda y se aplica después de reiniciar Taxo.

El ucraniano sigue siendo el idioma canónico de los valores de negocio almacenados. La localización solo afecta a la presentación: no reescribe valores de SQLite, datos plan/real ni archivos del usuario. Los instaladores de Windows y Windows 7 admiten los mismos ocho idiomas. La documentación actual de usuario y administración se mantiene en todos los idiomas del proyecto.

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

[Documentación en español](es/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).

<details>
<summary>Historial de versiones</summary>

## Cambios en 10.28-r6

10.28-r6 es un paso UX acotado de Issue #164. El área de personal tiene ahora una sola entrada visible de nivel superior, **Personal**, con navegación interna **Registro / Planificación / Parte de horas / Informes**. El horario de conductores existente sigue disponible mediante **Personal → Planificación**. Las rutas legacy/core/service se conservan internamente por compatibilidad. No cambian DB/esquema, plan/fact, cálculos de jornada, storage/backup, contenido de informes, helpers de nombre ni formularios oficiales. Issue #164 sigue abierto para la separación posterior Simple/Avanzado y la aceptación manual de UI.

## Cambios en 10.28-r3

10.28-r3 es un cambio de arquitectura de Issue #290 que conserva el comportamiento. `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` y `route_schedule_to_text` se trasladaron juntos de `main.py` al módulo puro `src/taxo/route_schedule.py`, sin duplicar la lógica de tiempo. Los nombres históricos `main.<name>` siguen disponibles mediante import/re-export. `main.py` pasó de 15.580 a 15.473 líneas. No cambian la UI/lógica de negocio, DB/esquema, plan/real, almacenamiento/backup, datos de usuario ni formularios oficiales ucranianos.

## Cambios en 10.28-r2

Al exportar un DOCX preparado, el nombre sugerido ya no muestra los últimos 8 caracteres del `snapshot_id` interno. Nuevo formato: `<título>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`; para fecha antigua o no válida se usa `дата-невідома`. Ambas pantallas de exportación usan `created_at` y `edit_revision` verificados. Snapshot/procedencia, store/index/catálogo, DB/esquema y contenido DOCX no cambian.
## Cambios en 10.27-r10

En **Documentos → crear una copia DOCX editable**, Taxo ya no propone `_edit` ni `Taxo_document_edit.docx`. Origen conocido: `<nombre-original>_копія-для-редагування.docx`; fallback: `Підготовлений_документ_копія-для-редагування.docx`. El contenido DOCX, snapshot, catálogo/almacenamiento, DB/esquema y plan/real no cambian.

## Cambios en 10.27-r9

En **Personal → Horario de trabajo simple**, el nombre PDF/XLSX sugerido para un solo empleado sin nombre ya no usa el identificador técnico `ID-...`. Si existe número de personal, Taxo usa `працівник-<número-de-personal>`; si faltan tanto el nombre como el número, usa `працівник-<Taxo-ID>`. Los nombres para empleados con nombre y para selecciones múltiples no cambian. Tampoco cambian los datos del horario, el contenido PDF/XLSX, DB/esquema, plan/real, almacenamiento/copias de seguridad ni los formularios oficiales ucranianos.

## Cambios de r8

En **Control №340 / balance de un conductor**, el nombre sugerido del PDF ahora coincide con el nombre de la función y el estándar UX común: `Контроль_340_YYYY-MM_<nombre>.pdf` en lugar de `Аналіз_340_<nombre>_YYYY_MM.pdf`. No cambian los cálculos, el contenido del PDF, la selección de conductor/mes, DB/esquema, plan/real, almacenamiento/backup ni los formularios oficiales ucranianos. Issue #164 sigue abierto para la línea UX/nombres de informes más amplia.

## Cambios de r7

En **Documentos de vehículos → Informe de estado**, el nombre PDF/XLSX propuesto incluye ahora la fecha, el alcance de vehículos (en servicio/todos) y el alcance de estados (problemas/todos). Las cuatro combinaciones de filtros tienen nombres distintos y legibles, evitando sobrescrituras accidentales. No cambian el contenido/filtros del informe, DB/esquema, reglas de negocio, almacenamiento/backup ni formularios oficiales ucranianos. Issue #164 sigue abierto para la línea UX/nombres de informes más amplia.

## Cambios de r6

En **Órdenes → Participantes / Vehículos**, la ayuda de selección y la identidad del diálogo de edición ajustan ahora el salto de línea al ancho real del contenedor. La regresión Tk verifica el selector a 760×520 y el diálogo de edición a 520×240, incluidas las acciones principales accesibles. Es un cambio solo de UI: no cambia DB/esquema, lógica de negocio, almacenamiento ni formularios oficiales ucranianos. Issue #556 sigue abierto para la aceptación manual más amplia de DPI/navegación.

## Cambios de r5

En **Personal → Informes → Tabla P-5**, los nombres de archivo distinguen ahora los dos alcances: `Табель_П5_YYYY-MM_активні-працівники.*` y `Табель_П5_YYYY-MM_усі-працівники.*`. Solo cambia el nombre sugerido del archivo; el contenido P-5, plan/real, base de datos, almacenamiento y backup no cambian. Issue #164 sigue abierto para la línea UX más amplia.

## Cambios de r4

r4 refuerza **Órdenes → Participantes / Vehículos**. Antes de guardar un rol o una nota, Taxo vuelve a comprobar la orden activa. Si la selección del registro cambió mientras el diálogo de edición seguía abierto, el diálogo antiguo rechaza la escritura, conserva la fila original y pide volver a abrir la edición. La regresión existente ya cubre añadir/buscar/editar/eliminar/reabrir/preview/DOCX/PDF/JPG y backup→restore. Issue #553 se cerró como completado tras la aceptación explícita del propietario y la promoción a Stable.

## Cambios de r1

r1 realiza una extracción sin cambiar el comportamiento: `waybill_date_range_label` y `waybill_time_label` se movieron de `main.py` a `src/taxo/waybill_datetime.py`. `main.py` bajó de 15.617 a 15.597 líneas. Los nombres `main.<function>` existentes siguen disponibles mediante import/re-export.

r1 no cambia el esquema de base de datos, plan/real, almacenamiento ni datos de usuario. La extracción previa r10 del odómetro/kilometraje permanece en `src/taxo/waybill_odometer.py`; el catálogo de documentos y las funciones source-owned siguen sin cambios.

</details>
