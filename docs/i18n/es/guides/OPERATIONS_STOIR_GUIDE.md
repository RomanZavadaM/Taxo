# Operaciones y STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets; START exacto **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publisher #47823128673 SUCCESS. r1 corrige la regresión de navegación introducida en 10.28-r6/r7: vuelven las entradas principales directas **Parte de horas**, **Horarios** e **Informes**. **Empleados → Registro / Planificación / Parte / Informes** se conserva como ruta adicional. Las pruebas de regresión ahora exigen que las entradas principales sigan visibles. DB/esquema, plan/fact, storage/backup y formularios oficiales no cambian. Issues #164/#556 siguen OPEN para la aceptación UX/manual más amplia.
<!-- TAXO_RELEASE_STATE_END -->

Operaciones cubre rutas, pares conductor–vehículo, hojas de ruta, órdenes y documentos preparados.

Las órdenes pueden contener varios empleados/vehículos y pares explícitos; participantes se editan. El papel firmado es la fuente primaria cuando el proceso de empresa así lo define.

Las hojas de ruta son documentos de salida desde plan/ruta, con calendario, viajes de varios días, odómetro plan/real, asignaciones y advertencias.

STOIR guarda hechos de mantenimiento/reparación y solicitudes separadas. Archivos reales adjuntos a eventos/solicitudes se copian a `Data/STOIRDocuments` y se enlazan al vehículo y registro exactos. Originales no se mueven/borran; se comprueban tamaño/hash y límites del workspace. Backup completo incluye archivos y metadatos.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
