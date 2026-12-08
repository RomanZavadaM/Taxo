# Solución de problemas

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable de nombres limpios. **Current Test = v10.29-r2**, fuente exacta e inmutable `a91e96f5ebac7c792f7358156914079babd7a669`, 8 assets, prerelease=true; START exact-source **1961/1961 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publisher #48036247867 SUCCESS. r2 es un paso acotado y sin cambios de comportamiento del Issue #290: `MONTH_NAMES_UA`, `fmt_date`, `month_dates` y `month_name_ua` pasaron de `main.py` a `src/taxo/calendar_values.py`; `main.py` 15.141 → 15.120 líneas. UI, DB/esquema, plan/fact, informes, storage/backup, formularios oficiales y datos de usuario no cambian. Issues #164/#290/#556 siguen OPEN.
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
