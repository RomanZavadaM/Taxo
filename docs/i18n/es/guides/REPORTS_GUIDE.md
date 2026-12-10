# Informes e impresión

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
