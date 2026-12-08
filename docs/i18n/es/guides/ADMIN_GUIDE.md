# Administración de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable de nombres limpios. **Current Test = v10.29-r2**, fuente exacta e inmutable `a91e96f5ebac7c792f7358156914079babd7a669`, 8 assets, prerelease=true; START exact-source **1961/1961 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publisher #48036247867 SUCCESS. r2 es un paso acotado y sin cambios de comportamiento del Issue #290: `MONTH_NAMES_UA`, `fmt_date`, `month_dates` y `month_name_ua` pasaron de `main.py` a `src/taxo/calendar_values.py`; `main.py` 15.141 → 15.120 líneas. UI, DB/esquema, plan/fact, informes, storage/backup, formularios oficiales y datos de usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

El workspace contiene todos los datos mutables y debe estar separado del programa. Puede ser local, SMB/NAS o sincronizado; solo una instancia debe poseerlo según el bloqueo.

En carpetas cloud no trabaje simultáneamente desde dos equipos.

Use backups ligeros regulares y copias completas periódicas. Antes de actualizar, importar masivamente o corregir en bloque, haga copia. Restore debe comprobar bases y archivos, no solo rutas.

Actualizar el programa no sustituye el workspace. Después revise inicio, workspace, personal, documentos de vehículo, parte, catálogo y backup.

10.27-r3 guarda la locale de UI como ajuste; cambiar idioma no migra ni traduce la base.

Use solo releases oficiales y verifique SHA-256. Los paquetes Windows/Win7 pasan controles malware/integridad. Nuevas dependencias deben cumplir licencias; PyMuPDF/fitz está prohibido.

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
