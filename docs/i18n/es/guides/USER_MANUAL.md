# Manual de usuario de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable con nombres limpios. **Current Test = v10.29-r3**, fuente exacta e inmutable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publicación #48076529394 / ejecución #153 SUCCESS. r3 es un paso acotado de Issue #290 que conserva el comportamiento: `monthly_shift_report_filename`, `_monthly_shift_print_cell` y `_split_month_days_a4` se trasladaron de `main.py` a `src/taxo/monthly_shift_values.py`; `main.py` 15.120 → 15.057 líneas. La UI, DB/esquema, plan/hecho, cálculos y contenido de informes, almacenamiento/copia de seguridad, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
