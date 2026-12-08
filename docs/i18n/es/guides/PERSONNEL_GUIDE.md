# Trabajo con personal

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable con nombres limpios. **Current Test = v10.29-r3**, fuente exacta e inmutable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publicación #48076529394 / ejecución #153 SUCCESS. r3 es un paso acotado de Issue #290 que conserva el comportamiento: `monthly_shift_report_filename`, `_monthly_shift_print_cell` y `_split_month_days_a4` se trasladaron de `main.py` a `src/taxo/monthly_shift_values.py`; `main.py` 15.120 → 15.057 líneas. La UI, DB/esquema, plan/hecho, cálculos y contenido de informes, almacenamiento/copia de seguridad, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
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

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
