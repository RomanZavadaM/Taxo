# Operaciones y STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Operaciones cubre rutas, pares conductor–vehículo, hojas de ruta, órdenes y documentos preparados.

Las órdenes pueden contener varios empleados/vehículos y pares explícitos; participantes se editan. El papel firmado es la fuente primaria cuando el proceso de empresa así lo define.

Las hojas de ruta son documentos de salida desde plan/ruta, con calendario, viajes de varios días, odómetro plan/real, asignaciones y advertencias.

STOIR guarda hechos de mantenimiento/reparación y solicitudes separadas. Archivos reales adjuntos a eventos/solicitudes se copian a `Data/STOIRDocuments` y se enlazan al vehículo y registro exactos. Originales no se mueven/borran; se comprueban tamaño/hash y límites del workspace. Backup completo incluye archivos y metadatos.

## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
