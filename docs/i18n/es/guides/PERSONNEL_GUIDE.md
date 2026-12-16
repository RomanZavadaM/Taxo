# Trabajo con personal

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Cree una ficha por empleado y asigne las funciones con sus fechas de vigencia. Compruebe el mes y las horas reales antes de generar P-5.

En la hoja de horas P-5, seleccione el formato y guarde el informe. «Abrir último» permite volver a consultarlo.

Desplácese por la vista previa de la orden. Los controles para crear, imprimir y cerrar siguen disponibles. Solo se pueden editar las órdenes que admiten cambios.

Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.


## P-5

En Personal → Informes, elija **PDF — para imprimir** o **Excel — para editar** y use una sola acción **Guardar…**. **Abrir el último** sigue el formato seleccionado. Los datos P-5, reglas plan/fact y contenido no cambian.

Introduzca cada empleado una vez. Datos laborales y roles especiales están separados y los roles tienen fechas para preservar historia.

Los XLSX oficiales compatibles se detectan y previsualizan. Se puede solo comparar, rellenar vacíos o aceptar cambios sin conflicto. Valores externos vacíos nunca borran automáticamente datos locales.

En documentos, **obligatorio** y **controlar vigencia** son independientes. Copias gestionadas se guardan en `Data/EmployeeDocuments`; archivar una copia antigua no elimina la obligación.

La planificación mensual soporta Lun–Vie, 2/2, 3/3, diario y días elegidos. La planificación detallada añade roles, horas exactas, D+, lugares y ciclos. Hechos/ausencias no se sobrescriben en silencio. La planificación de rutas de conductores es especializada y separada.

Los regímenes definen normas; no suponga ocho horas universales. Ausencias tienen prioridad sin borrar plan histórico.

P-5 y balances mantienen plan y real diferenciados; si solo hay plan el usuario decide explícitamente si se usa en el informe.
