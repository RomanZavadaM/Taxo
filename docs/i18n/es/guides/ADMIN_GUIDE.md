# Administración de Taxo

> **Current Test 10.28-r4:** cambio solo de arquitectura Issue #290 — las conversiones de duración pasan a `src/taxo/duration_values.py`; comportamiento, DB/esquema, plan/fact y storage no cambian. Stable/Latest sigue en **10.28-r3**.

El workspace contiene todos los datos mutables y debe estar separado del programa. Puede ser local, SMB/NAS o sincronizado; solo una instancia debe poseerlo según el bloqueo.

En carpetas cloud no trabaje simultáneamente desde dos equipos.

Use backups ligeros regulares y copias completas periódicas. Antes de actualizar, importar masivamente o corregir en bloque, haga copia. Restore debe comprobar bases y archivos, no solo rutas.

Actualizar el programa no sustituye el workspace. Después revise inicio, workspace, personal, documentos de vehículo, parte, catálogo y backup.

10.27-r3 guarda la locale de UI como ajuste; cambiar idioma no migra ni traduce la base.

Use solo releases oficiales y verifique SHA-256. Los paquetes Windows/Win7 pasan controles malware/integridad. Nuevas dependencias deben cumplir licencias; PyMuPDF/fitz está prohibido.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
