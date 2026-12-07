# Tacógrafo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r10**, fuente exacta `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets; START 1944/1944, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47789161383 SUCCESS. r10 es un paso de arquitectura acotado de Issue #290: `_merge_dt_intervals` y `_subtract_dt_intervals` pasaron de `main.py` a `src/taxo/datetime_intervals.py`; `main.py` 15.172 → 15.141 líneas. No cambian UI, DB/esquema, plan/fact, reglas de atestación, storage/backup, formularios oficiales ni comportamiento del usuario. Issue #290 sigue OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Taxo admite escaneos de discos analógicos como dominio fuente separado.

Flujo: elegir conductor/vehículo/fecha → añadir/abrir escaneo → usar reconocimiento solo como candidato → revisar/editar intervalos → confirmar → usar informes/estadísticas.

El escaneo se almacena con ID estable; el catálogo lo muestra read-only y puede navegar al registro exacto.

El reconocimiento automático no es un hecho confirmado. Debe verificarse antes de usarlo en análisis de tiempo. Base de tacógrafo y bytes de escaneo participan en backup según las reglas establecidas.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
