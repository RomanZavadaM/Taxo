# Documentación de Taxo — Español

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 05.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r7**, fuente exacta `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47552575001 SUCCESS. r7 alinea el menú **«Secciones»** con la navegación de personal: queda una ruta canónica **«Personal»** → Registro; las entradas duplicadas **«Parte de horas»** y **«Horario de conductores»** se eliminan solo de ese menú, mientras las rutas legacy/core/service y las funciones siguen disponibles mediante Personal/rutas de compatibilidad. No cambian DB/esquema, plan/fact, cálculos, storage/backup, contenido de informes, helpers de nombre ni formularios oficiales.
<!-- TAXO_RELEASE_STATE_END -->

Este árbol contiene la documentación actual de Taxo en español. El ucraniano sigue siendo el idioma canónico de los datos de negocio; la localización solo modifica la presentación.

- r5 es un cambio UX de Issue #164: elegir formato + una acción Guardar para P-5, estado de documentos del vehículo e informes de jornada; Control №340 usa un nombre único.
- r4 es un cambio solo de arquitectura para Issue #290: los helpers de duración pasan a `src/taxo/duration_values.py`; `main.py` 15.473 → 15.414; comportamiento y contratos de datos no cambian.
- r3 es un cambio solo de arquitectura para Issue #290: los helpers de horario de ruta/tiempo se movieron a `src/taxo/route_schedule.py`; `main.py` 15.580 → 15.473; comportamiento, DB/esquema y almacenamiento no cambian.

## Estado actual de la versión
- **Stable / Latest:** 10.28-r3, fuente exacta `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets sin cambios, prerelease=false, GitHub Latest; promoción #47406626938 SUCCESS.
- **Current Test:** v10.28-r6, fuente exacta `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, 8 assets, prerelease=true; START 1924/1924 + controles de plataforma/seguridad PASS; publisher #47541771131 SUCCESS.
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
