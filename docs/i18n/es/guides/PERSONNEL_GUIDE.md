# Trabajo con personal

Introduzca cada empleado una vez. Datos laborales y roles especiales están separados y los roles tienen fechas para preservar historia.

Los XLSX oficiales compatibles se detectan y previsualizan. Se puede solo comparar, rellenar vacíos o aceptar cambios sin conflicto. Valores externos vacíos nunca borran automáticamente datos locales.

En documentos, **obligatorio** y **controlar vigencia** son independientes. Copias gestionadas se guardan en `Data/EmployeeDocuments`; archivar una copia antigua no elimina la obligación.

La planificación mensual soporta Lun–Vie, 2/2, 3/3, diario y días elegidos. La planificación detallada añade roles, horas exactas, D+, lugares y ciclos. Hechos/ausencias no se sobrescriben en silencio. La planificación de rutas de conductores es especializada y separada.

Los regímenes definen normas; no suponga ocho horas universales. Ausencias tienen prioridad sin borrar plan histórico.

P-5 y balances mantienen plan y real diferenciados; si solo hay plan el usuario decide explícitamente si se usa en el informe.
