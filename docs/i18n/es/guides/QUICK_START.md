# Inicio rápido — Taxo

Para trabajo normal use **Stable/Latest 10.27-r4**. No hay un Current Test separado más reciente; la siguiente revisión libre es 10.27-r5.

Windows ofrece Setup y Portable; Windows 7 SP1 x64 usa el paquete Windows7_x64. macOS dispone de arm64/x86_64. START.bat es principalmente para pruebas de fuente. No ejecute START.bat dentro del ZIP: extraiga todo.

En el primer inicio elija un workspace separado, por ejemplo `TaxoData`. Allí se guardan bases, documentos, escaneos, backups, Output y logs.

Complete: empresa → empleados/conductores → vehículos → rutas → numeración → horarios → tiempo de trabajo. Haga backup antes del uso real, cambios masivos o actualizaciones.

Stable 10.27-r4 admite ucraniano, inglés, alemán, español, francés, coreano, japonés y chino simplificado. Elija **Idioma** en el menú. Se guarda y se aplica después de reiniciar. La localización solo cambia la presentación y no reescribe datos de trabajo ni formularios oficiales ucranianos.

Para SMB/NAS respete el bloqueo del workspace. En OneDrive/Dropbox/Google Drive cierre el primer Taxo, espere sincronización y luego abra el segundo.

Tras actualizar revise inicio, workspace, un rol, un día de parte, un documento de vehículo, catálogo y backup/restore.
