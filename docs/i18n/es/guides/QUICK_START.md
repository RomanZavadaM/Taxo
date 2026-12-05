# Inicio rápido — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 05.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r5**, fuente exacta `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47532974349 SUCCESS. r5 unifica los informes: **elegir formato → una acción «Guardar…»** para P-5, estado de documentos del vehículo e informes de jornada; P-5 usa una sola acción «Abrir el último»; se unifica el nombre Control №340. No cambian cálculos, DB/esquema, plan/fact, storage/backup, helpers de nombre ni rutas de navegación.
<!-- TAXO_RELEASE_STATE_END -->

Para trabajo normal use **Stable/Latest 10.28-r3**. Current Test es v10.28-r4; Stable/Latest permanece v10.28-r3.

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
