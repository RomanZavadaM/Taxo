# Tacógrafo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets; START exacto **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publisher #47823128673 SUCCESS. r1 corrige la regresión de navegación introducida en 10.28-r6/r7: vuelven las entradas principales directas **Parte de horas**, **Horarios** e **Informes**. **Empleados → Registro / Planificación / Parte / Informes** se conserva como ruta adicional. Las pruebas de regresión ahora exigen que las entradas principales sigan visibles. DB/esquema, plan/fact, storage/backup y formularios oficiales no cambian. Issues #164/#556 siguen OPEN para la aceptación UX/manual más amplia.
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
