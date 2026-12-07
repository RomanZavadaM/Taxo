# Documentación de Taxo — Español

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con los mismos 8 assets canónicos. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integridad PASS. El publisher de Test #47823128673 y el de promoción Stable #47826029577 terminaron correctamente; la promoción reutilizó el mismo tag, fuente y assets sin recompilar ni mover el tag. Stable anterior / rollback: **v10.28-r3**. r1 restaura accesos directos **Parte de horas / Horarios / Informes** y conserva **Empleados → Registro / Planificación / Parte / Informes** como ruta adicional. DB/esquema, plan/fact, storage/backup y formularios oficiales no cambian. Issues #164/#556 siguen OPEN para una aceptación UX manual más amplia.

> **Assets Stable:** los archivos publicados de 10.29-r1 usan nombres limpios sin el marcador interno `candidate`; versión/tag/fuente del producto no cambian y los paquetes no se recompilaron.
<!-- TAXO_RELEASE_STATE_END -->

Este árbol contiene la documentación actual de Taxo en español. El ucraniano sigue siendo el idioma canónico de los datos de negocio; la localización solo modifica la presentación.

- r5 es un cambio UX de Issue #164: elegir formato + una acción Guardar para P-5, estado de documentos del vehículo e informes de jornada; Control №340 usa un nombre único.
- r4 es un cambio solo de arquitectura para Issue #290: los helpers de duración pasan a `src/taxo/duration_values.py`; `main.py` 15.473 → 15.414; comportamiento y contratos de datos no cambian.
- r3 es un cambio solo de arquitectura para Issue #290: los helpers de horario de ruta/tiempo se movieron a `src/taxo/route_schedule.py`; `main.py` 15.580 → 15.473; comportamiento, DB/esquema y almacenamiento no cambian.

## Estado actual de la versión
- **Stable / Latest:** **10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets sin cambios, prerelease=false, GitHub Latest; promoción Stable #47826029577 SUCCESS.
- **Stable anterior / rollback:** 10.28-r3.
- r1 elimina el ID interno del snapshot del nombre sugerido del DOCX preparado y usa fecha/hora legible + revisión.
- Issue #164 sigue abierto; Issue #556 sigue abierto para aceptación manual DPI/navegación.
- Test anterior: 10.28-r2.
## Guías
- [Inicio rápido](guides/QUICK_START.md)
- [Manual de usuario](guides/USER_MANUAL.md)
- [Administración y copias](guides/ADMIN_GUIDE.md)
- [Personal](guides/PERSONNEL_GUIDE.md)
- [Informes](guides/REPORTS_GUIDE.md)
- [Operaciones y STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [Tacógrafo](guides/TACHOGRAPH_GUIDE.md)
- [Solución de problemas](guides/TROUBLESHOOTING.md)

## Sistema
- [Visión general](SYSTEM_OVERVIEW.md)
- [Modelo de datos y almacenamiento](DATA_MODEL_AND_STORAGE.md)
- [Almacenamiento documental e IA](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Estado del producto](PRODUCT_STATUS.md)
- [Legal y copyright](LEGAL_AND_COPYRIGHT.md)

WORKLOG, notas de versión y auditorías históricas permanecen en el historial canónico y no se reescriben retroactivamente.
