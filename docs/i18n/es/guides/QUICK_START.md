# Inicio rápido — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable con nombres limpios. **Current Test = v10.29-r3**, fuente exacta e inmutable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publicación #48076529394 / ejecución #153 SUCCESS. r3 es un paso acotado de Issue #290 que conserva el comportamiento: `monthly_shift_report_filename`, `_monthly_shift_print_cell` y `_split_month_days_a4` se trasladaron de `main.py` a `src/taxo/monthly_shift_values.py`; `main.py` 15.120 → 15.057 líneas. La UI, DB/esquema, plan/hecho, cálculos y contenido de informes, almacenamiento/copia de seguridad, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Windows ofrece Setup y Portable; Windows 7 SP1 x64 usa el paquete Windows7_x64. macOS dispone de arm64/x86_64. START.bat es principalmente para pruebas de fuente. No ejecute START.bat dentro del ZIP: extraiga todo.

En el primer inicio elija un workspace separado, por ejemplo `TaxoData`. Allí se guardan bases, documentos, escaneos, backups, Output y logs.

Complete: empresa → empleados/conductores → vehículos → rutas → numeración → horarios → tiempo de trabajo. Haga backup antes del uso real, cambios masivos o actualizaciones.

Stable 10.29-r1 admite ucraniano, inglés, alemán, español, francés, coreano, japonés y chino simplificado. Elija **Idioma** en el menú. Se guarda y se aplica después de reiniciar. La localización solo cambia la presentación y no reescribe datos de trabajo ni formularios oficiales ucranianos.

Para SMB/NAS respete el bloqueo del workspace. En OneDrive/Dropbox/Google Drive cierre el primer Taxo, espere sincronización y luego abra el segundo.

Tras actualizar revise inicio, workspace, un rol, un día de parte, un documento de vehículo, catálogo y backup/restore.

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
