# Administración de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

El workspace contiene todos los datos mutables y debe estar separado del programa. Puede ser local, SMB/NAS o sincronizado; solo una instancia debe poseerlo según el bloqueo.

En carpetas cloud no trabaje simultáneamente desde dos equipos.

Use backups ligeros regulares y copias completas periódicas. Antes de actualizar, importar masivamente o corregir en bloque, haga copia. Restore debe comprobar bases y archivos, no solo rutas.

Actualizar el programa no sustituye el workspace. Después revise inicio, workspace, personal, documentos de vehículo, parte, catálogo y backup.

10.27-r3 guarda la locale de UI como ajuste; cambiar idioma no migra ni traduce la base.

Use solo releases oficiales y verifique SHA-256. Los paquetes Windows/Win7 pasan controles malware/integridad. Nuevas dependencias deben cumplir licencias; PyMuPDF/fitz está prohibido.

## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
