# Operaciones y STOIR

> **Current Test 10.28-r4:** cambio solo de arquitectura Issue #290 — las conversiones de duración pasan a `src/taxo/duration_values.py`; comportamiento, DB/esquema, plan/fact y storage no cambian. Stable/Latest sigue en **10.28-r3**.

Operaciones cubre rutas, pares conductor–vehículo, hojas de ruta, órdenes y documentos preparados.

Las órdenes pueden contener varios empleados/vehículos y pares explícitos; participantes se editan. El papel firmado es la fuente primaria cuando el proceso de empresa así lo define.

Las hojas de ruta son documentos de salida desde plan/ruta, con calendario, viajes de varios días, odómetro plan/real, asignaciones y advertencias.

STOIR guarda hechos de mantenimiento/reparación y solicitudes separadas. Archivos reales adjuntos a eventos/solicitudes se copian a `Data/STOIRDocuments` y se enlazan al vehículo y registro exactos. Originales no se mueven/borran; se comprueban tamaño/hash y límites del workspace. Backup completo incluye archivos y metadatos.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
