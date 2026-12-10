# Documentación de Taxo — Español

<!-- TAXO_RELEASE_STATE_START -->
- **Stable / Latest:** **10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest; promoción Stable #48631111429 / ejecución #159 SUCCESS.
<!-- TAXO_RELEASE_STATE_END -->

Este árbol contiene la documentación actual de Taxo en español. El ucraniano sigue siendo el idioma canónico de los datos de negocio; la localización solo modifica la presentación.

- r5 es un cambio UX de Issue #164: elegir formato + una acción Guardar para P-5, estado de documentos del vehículo e informes de jornada; Control №340 usa un nombre único.
- r4 es un cambio solo de arquitectura para Issue #290: los helpers de duración pasan a `src/taxo/duration_values.py`; `main.py` 15.473 → 15.414; comportamiento y contratos de datos no cambian.
- r3 es un cambio solo de arquitectura para Issue #290: los helpers de horario de ruta/tiempo se movieron a `src/taxo/route_schedule.py`; `main.py` 15.580 → 15.473; comportamiento, DB/esquema y almacenamiento no cambian.

## Estado actual de la versión
- **Stable / Latest:** **10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest; promoción Stable #48631111429 / ejecución #159 SUCCESS.
- **Stable anterior / rollback:** 10.29-r1.
- r1 elimina el ID interno del snapshot del nombre sugerido del DOCX preparado y usa fecha/hora legible + revisión.
- Issue #164 sigue abierto; Issue #556 sigue abierto para aceptación manual DPI/navegación.
- **Current Test:** no hay una versión de prueba más nueva que Stable 10.29-r8.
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
