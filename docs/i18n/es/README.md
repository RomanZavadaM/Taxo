# Documentación de Taxo — Español

Este árbol contiene la documentación actual de Taxo en español. El ucraniano sigue siendo el idioma canónico de los datos de negocio; la localización solo modifica la presentación.

## Estado de versiones
- **Stable / Latest:** 10.27-r4.
- **Current Test:** 10.27-r9, fuente exacta `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`, 8 assets, prerelease=true; publisher #47288274106 SUCCESS.
- r8 solo cambia el nombre PDF sugerido de Control №340 a `Контроль_340_YYYY-MM_<nombre>.pdf`; los cálculos y el contenido PDF no cambian.
- Issue #164 sigue abierto para la línea UX/nombres de informes; Issue #556 sigue abierto para la aceptación manual de DPI/navegación.
- Test anterior: 10.27-r8.

- r9 solo cambia el fallback del nombre de archivo del horario mensual simple para un empleado sin nombre: `працівник-<número-de-personal>` o `працівник-<Taxo-ID>`; los datos y el contenido del documento no cambian.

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
