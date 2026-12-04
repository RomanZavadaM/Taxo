# Manual de usuario de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 04.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r4**, fuente exacta `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS. r4 es solo arquitectura: los helpers de duración se movieron a `src/taxo/duration_values.py`; no cambian comportamiento de usuario, DB/esquema, plan/fact, storage/backup, datos ni formularios oficiales ucranianos.
<!-- TAXO_RELEASE_STATE_END -->

Para despacho, control de tiempo, RR. HH., vehículos/rutas y revisión de tacógrafo.

## Navegación
Personal, Control horario, Horarios, Vehículos, Rutas, Documentos, Tacógrafo, Informes y Configuración. Operaciones añade órdenes, correspondencia, instrucciones, prácticas y STOIR.

## Personal
Cree cada empleado una vez. Los roles tienen fechas. «Obligatorio» y «controlar vigencia» son independientes. Los archivos seleccionados se copian al workspace gestionado. Los XLSX oficiales compatibles se previsualizan; campos externos vacíos no borran datos locales y conflictos de identidad requieren revisión.

## Plan y tiempo
Plan y real son diferentes. Plan mensual, turnos, regímenes y ausencias no deben sobrescribir hechos confirmados. La planificación de rutas del conductor permanece separada.

## Vehículos y TCC
Fichas con registro, uso/propiedad, odómetro y documentos. Puede haber varios documentos activos; archivar es explícito. TCC y conductor operativo son relaciones separadas.

## Operaciones
Rutas con escenarios exactos. Hojas de ruta desde plan/ruta, viajes de varios días, odómetro y advertencias. Órdenes con empleados, vehículos/pares y DOCX/PDF/JPG.

## Documentos y correspondencia
El catálogo no duplica archivos. **Abrir seleccionado** abre el archivo; **Ir al origen** abre el registro. Firma en papel y escaneo son hechos distintos. Correspondencia mantiene entrada/salida, adjuntos, envío/recepción real, estados, plazos y casos.

## Instrucciones/STOIR/tacógrafo
Crear un documento no significa realizar una instrucción. STOIR conserva eventos/solicitudes y adjuntos reales. El reconocimiento del tacógrafo es candidato hasta verificación manual.

## Backup
Haga copias periódicas y copia completa antes de migrar equipo. Pruebe la restauración en una ubicación nueva/de prueba.

## Stable 10.28-r3 — actualización

- Stable / Latest es **v10.28-r3**, fuente exacta del producto `18a3109524e5ca935d05e89f65baf6f9171d1747`, con 8 assets verificados.
- Frente a v10.27-r4, r1/r2 hacen legibles los nombres sugeridos de DOCX/PDF preparados y eliminan IDs internos; r3 es solo arquitectura y mueve helpers de horario de ruta/tiempo a `src/taxo/route_schedule.py`.
- r3 no cambia comportamiento de UI/negocio, DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario ni formularios oficiales ucranianos.
- Los datos del workspace permanecen fuera del release. Haga un backup antes de actualizar; no requiere migración de datos.
