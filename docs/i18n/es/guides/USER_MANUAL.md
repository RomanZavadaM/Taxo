# Manual de usuario de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 05.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r7**, fuente exacta `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47552575001 SUCCESS. r7 alinea el menú **«Secciones»** con la navegación de personal: queda una ruta canónica **«Personal»** → Registro; las entradas duplicadas **«Parte de horas»** y **«Horario de conductores»** se eliminan solo de ese menú, mientras las rutas legacy/core/service y las funciones siguen disponibles mediante Personal/rutas de compatibilidad. No cambian DB/esquema, plan/fact, cálculos, storage/backup, contenido de informes, helpers de nombre ni formularios oficiales.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — guardado unificado de informes

Para P-5, **Estado de documentos de vehículos** y los informes de jornada, primero se elige **PDF — para imprimir** o **Excel — para editar**, y después se usa una sola acción **Guardar…**. En P-5, **Abrir el último** abre el último archivo del formato seleccionado. Los diálogos usan de forma coherente «Control №340». El contenido y los cálculos no cambian.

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
