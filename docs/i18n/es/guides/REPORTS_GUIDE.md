# Informes e impresión

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r10**, fuente exacta `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets; START 1944/1944, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47789161383 SUCCESS. r10 es un paso de arquitectura acotado de Issue #290: `_merge_dt_intervals` y `_subtract_dt_intervals` pasaron de `main.py` a `src/taxo/datetime_intervals.py`; `main.py` 15.172 → 15.141 líneas. No cambian UI, DB/esquema, plan/fact, reglas de atestación, storage/backup, formularios oficiales ni comportamiento del usuario. Issue #290 sigue OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test v10.28-r9 — informe de documentos del vehículo en viewport pequeño

En **«Estado de documentos del vehículo»**, la fecha, los dos filtros, el resumen y las acciones usan ahora filas separadas, por lo que los controles confirmados siguen siendo accesibles en el viewport de estrés Tk determinista de 900×540. No cambian los datos, las reglas de vencimiento, el contenido PDF/XLSX, el helper de nombre ni storage; #556 sigue abierto para DPI físico y una aceptación UI manual más amplia.


## 10.28-r5 — guardado unificado de informes

Para P-5, **Estado de documentos de vehículos** y los informes de jornada, primero se elige **PDF — para imprimir** o **Excel — para editar**, y después se usa una sola acción **Guardar…**. En P-5, **Abrir el último** abre el último archivo del formato seleccionado. Los diálogos usan de forma coherente «Control №340». El contenido y los cálculos no cambian.

Taxo genera PDF y/o Excel para partes, horarios, personal, control trabajo/descanso del conductor, registro de 60 días, hojas de ruta, certificados de actividad, estado de documentos de vehículos y otros registros.

No se inventan hechos ausentes. PDF está orientado a impresión; Excel a edición/análisis controlados. Revise antes del uso oficial. Firma en papel y escaneo son hechos diferentes. Output generado no se convierte automáticamente en documento fuente.

En horarios de personal seleccione explícitamente personas. Informes de vehículos son sensibles a fecha; el control local no depende de conciliación estatal.

PDF/imágenes pueden verse internamente; DOCX se abre externamente cuando corresponde. Si falta un archivo generado, regenérelo desde su registro propietario.

## Nombres de archivo del informe de documentos del vehículo — 10.27-r7
El nombre sugerido para PDF/XLSX incluye ahora fecha del informe, alcance de vehículos (`en servicio` o `todos`) y alcance de estados (`problemas/avisos` o `todos los estados`). El contenido y los filtros no cambian; solo se evita que distintas combinaciones propongan el mismo nombre.

## Nombre PDF de Control №340 — 10.27-r8
Para **Control №340 / balance de un conductor**, el nombre PDF sugerido ahora es `Контроль_340_YYYY-MM_<nombre>.pdf` en lugar de `Аналіз_340_<nombre>_YYYY_MM.pdf`. Los cálculos, el contenido PDF y los datos del informe no cambian; solo cambia el nombre sugerido.


## Fallback del nombre del horario mensual simple — 10.27-r9
Para un solo empleado sin nombre, Taxo ya no propone `ID-...` en el nombre PDF/XLSX. Usa `працівник-<número-de-personal>` si existe ese número; de lo contrario, `працівник-<Taxo-ID>`. Los nombres para empleados con nombre y selecciones múltiples, los datos y el contenido del documento no cambian.

## Nombre de la copia DOCX editable — 10.27-r10
Taxo propone `<nombre-original>_копія-для-редагування.docx`; sin ruta de origen usa `Підготовлений_документ_копія-для-редагування.docx`. El documento, snapshot, registro, catálogo y almacenamiento no cambian.

## Arquitectura del horario de ruta — 10.28-r3
10.28-r3 no cambia el contenido de los informes ni las reglas de impresión. El parser/serializer de puntos de ruta y los helpers de tiempo compartidos se movieron juntos de `main.py` a `src/taxo/route_schedule.py`, sin duplicar `time_to_minutes`. El API histórico `main.<name>` se mantiene. Los valores de ruta de la hoja de viaje, el cambio de medianoche, DB/esquema, plan/real, almacenamiento y formularios oficiales ucranianos no cambian.

## Nombre del DOCX preparado — 10.28-r2
El nombre DOCX sugerido ahora es `<título>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` y ya no muestra el ID interno del snapshot. Para fecha antigua/no válida se usa `дата-невідома`. Snapshot, procedencia, registro, almacenamiento y contenido DOCX no cambian.

## Nombre del PDF preparado — 10.28-r2
Para una copia PDF controlada, Taxo propone `<título>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`; las fechas antiguas no legibles usan `дата-невідома`. El ID interno ya no aparece. El contenido PDF y la procedencia no cambian.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
