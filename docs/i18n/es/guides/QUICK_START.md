# Inicio rápido — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r10**, fuente exacta `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets; START 1944/1944, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47789161383 SUCCESS. r10 es un paso de arquitectura acotado de Issue #290: `_merge_dt_intervals` y `_subtract_dt_intervals` pasaron de `main.py` a `src/taxo/datetime_intervals.py`; `main.py` 15.172 → 15.141 líneas. No cambian UI, DB/esquema, plan/fact, reglas de atestación, storage/backup, formularios oficiales ni comportamiento del usuario. Issue #290 sigue OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Para trabajo normal use **Stable/Latest 10.28-r3**. Current Test es v10.28-r9; Stable/Latest permanece v10.28-r3.

Windows ofrece Setup y Portable; Windows 7 SP1 x64 usa el paquete Windows7_x64. macOS dispone de arm64/x86_64. START.bat es principalmente para pruebas de fuente. No ejecute START.bat dentro del ZIP: extraiga todo.

En el primer inicio elija un workspace separado, por ejemplo `TaxoData`. Allí se guardan bases, documentos, escaneos, backups, Output y logs.

Complete: empresa → empleados/conductores → vehículos → rutas → numeración → horarios → tiempo de trabajo. Haga backup antes del uso real, cambios masivos o actualizaciones.

Stable 10.28-r3 admite ucraniano, inglés, alemán, español, francés, coreano, japonés y chino simplificado. Elija **Idioma** en el menú. Se guarda y se aplica después de reiniciar. La localización solo cambia la presentación y no reescribe datos de trabajo ni formularios oficiales ucranianos.

Para SMB/NAS respete el bloqueo del workspace. En OneDrive/Dropbox/Google Drive cierre el primer Taxo, espere sincronización y luego abra el segundo.

Tras actualizar revise inicio, workspace, un rol, un día de parte, un documento de vehículo, catálogo y backup/restore.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Dentro de la línea 10.28, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
