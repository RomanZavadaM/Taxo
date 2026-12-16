# Manual de usuario de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

En el informe de documentos de vehículos, elija PDF o Excel y guarde. «Abrir último» recupera el último archivo guardado correctamente en esta ventana. Cambiar el formato o cancelar el guardado mantiene esa referencia.

Desplácese por la vista previa de la orden. Los controles para crear, imprimir y cerrar siguen disponibles. Solo se pueden editar las órdenes que admiten cambios.

Al cerrar o cancelar una ruta, un formulario de mantenimiento o reparación o un intervalo del tacógrafo con cambios, elija No para seguir editando o Sí para descartarlos.

Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.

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
