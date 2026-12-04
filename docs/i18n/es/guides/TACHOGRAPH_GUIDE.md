# Tacógrafo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 04.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r4**, fuente exacta `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS. r4 es solo arquitectura: los helpers de duración se movieron a `src/taxo/duration_values.py`; no cambian comportamiento de usuario, DB/esquema, plan/fact, storage/backup, datos ni formularios oficiales ucranianos.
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
