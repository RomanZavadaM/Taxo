# Manual de usuario de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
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

## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
