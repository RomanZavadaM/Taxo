# Trabajo con personal

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Use la única entrada de nivel superior **Personal**. Dentro puede cambiar entre **Registro / Planificación / Parte de horas / Informes**. El horario de conductores existente sigue disponible mediante **Personal → Planificación**. Las rutas legacy/core/service se conservan internamente por compatibilidad; los datos de personal, las reglas plan/fact y los cálculos no cambian.


## UX del informe P-5 desde 10.28-r5 (vigente también en r6)

En Personal → Informes, elija **PDF — para imprimir** o **Excel — para editar** y use una sola acción **Guardar…**. **Abrir el último** sigue el formato seleccionado. Los datos P-5, reglas plan/fact y contenido no cambian.

Introduzca cada empleado una vez. Datos laborales y roles especiales están separados y los roles tienen fechas para preservar historia.

Los XLSX oficiales compatibles se detectan y previsualizan. Se puede solo comparar, rellenar vacíos o aceptar cambios sin conflicto. Valores externos vacíos nunca borran automáticamente datos locales.

En documentos, **obligatorio** y **controlar vigencia** son independientes. Copias gestionadas se guardan en `Data/EmployeeDocuments`; archivar una copia antigua no elimina la obligación.

La planificación mensual soporta Lun–Vie, 2/2, 3/3, diario y días elegidos. La planificación detallada añade roles, horas exactas, D+, lugares y ciclos. Hechos/ausencias no se sobrescriben en silencio. La planificación de rutas de conductores es especializada y separada.

Los regímenes definen normas; no suponga ocho horas universales. Ausencias tienen prioridad sin borrar plan histórico.

P-5 y balances mantienen plan y real diferenciados; si solo hay plan el usuario decide explícitamente si se usa en el informe.

## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
