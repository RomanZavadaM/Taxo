# Solución de problemas

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 06.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r9**, fuente exacta `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets; START 1938/1938, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47690626094 SUCCESS. r9 es un paso de arquitectura acotado de Issue #290: 12 helpers puros de normalización/integridad de segmentos de trabajo pasaron de `main.py` a `src/taxo/worklog_segments.py`; `main.py` 15.414 → 15.172 líneas. No cambian UI, DB/esquema, plan/fact, storage/backup, formularios oficiales ni comportamiento del usuario. Issue #290 sigue OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**No inicia:** extraiga/instale el paquete completo; no ejecute START.bat desde ZIP.

**Workspace inaccesible:** compruebe ruta, permisos y bloqueo. En carpetas sincronizadas espere y evite uso paralelo.

**Falta una copia documental:** una ruta en DB no prueba que existan bytes. Compruebe almacenamiento gestionado y backup completo; sin fuente/backup no se puede reconstruir el original.

**Informe sin real:** plan y real son distintos; introduzca/confirme el real o use una opción explícita que permita plan.

**Idioma no cambia:** 10.27-r3 aplica el idioma guardado tras reiniciar.

**Idioma del instalador incorrecto:** reinicie el instalador y seleccione uno de ocho; el idioma de la aplicación se elige aparte.

Después de actualizar compruebe inicio, workspace, rol, documento de vehículo, día de parte, catálogo y backup/restore.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
