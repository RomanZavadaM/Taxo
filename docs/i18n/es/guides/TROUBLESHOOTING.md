# Solución de problemas

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable con nombres limpios. **Current Test = v10.29-r3**, fuente exacta e inmutable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publicación #48076529394 / ejecución #153 SUCCESS. r3 es un paso acotado de Issue #290 que conserva el comportamiento: `monthly_shift_report_filename`, `_monthly_shift_print_cell` y `_split_month_days_a4` se trasladaron de `main.py` a `src/taxo/monthly_shift_values.py`; `main.py` 15.120 → 15.057 líneas. La UI, DB/esquema, plan/hecho, cálculos y contenido de informes, almacenamiento/copia de seguridad, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**No inicia:** extraiga/instale el paquete completo; no ejecute START.bat desde ZIP.

**Workspace inaccesible:** compruebe ruta, permisos y bloqueo. En carpetas sincronizadas espere y evite uso paralelo.

**Falta una copia documental:** una ruta en DB no prueba que existan bytes. Compruebe almacenamiento gestionado y backup completo; sin fuente/backup no se puede reconstruir el original.

**Informe sin real:** plan y real son distintos; introduzca/confirme el real o use una opción explícita que permita plan.

**Idioma no cambia:** 10.27-r3 aplica el idioma guardado tras reiniciar.

**Idioma del instalador incorrecto:** reinicie el instalador y seleccione uno de ocho; el idioma de la aplicación se elige aparte.

Después de actualizar compruebe inicio, workspace, rol, documento de vehículo, día de parte, catálogo y backup/restore.

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
