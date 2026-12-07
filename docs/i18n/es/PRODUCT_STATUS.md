# Taxo — estado del producto

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 07.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con los mismos 8 assets canónicos. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integridad PASS. El publisher de Test #47823128673 y el de promoción Stable #47826029577 terminaron correctamente; la promoción reutilizó el mismo tag, fuente y assets sin recompilar ni mover el tag. Stable anterior / rollback: **v10.28-r3**. r1 restaura accesos directos **Parte de horas / Horarios / Informes** y conserva **Empleados → Registro / Planificación / Parte / Informes** como ruta adicional. DB/esquema, plan/fact, storage/backup y formularios oficiales no cambian. Issues #164/#556 siguen OPEN para una aceptación UX manual más amplia.

> **Assets Stable:** tras el mantenimiento del release, los archivos publicados de 10.29-r1 usan nombres limpios sin `candidate`; versión/tag/fuente exacta no cambian, los 7 assets ZIP/EXE no se recompilaron y conservaron ID/SHA-256; el manifiesto checksum se actualizó para los nuevos nombres.
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — arquitectura de segmentos de trabajo
- 12 helpers puros de normalización/integridad pasaron de `main.py` a `src/taxo/worklog_segments.py`.
- El acceso antiguo `main.<name>` / `core.<name>` se conserva mediante import/re-export.
- `main.py`: 15.414 → 15.172 líneas.
- Sin cambios en UI, DB/esquema, plan/fact, storage/backup, datos de usuario ni formularios oficiales.
- Issue #290 sigue OPEN.

## 10.28-r5 — UX de informes y terminología
- P-5: un selector de formato + una acción **Guardar…** + una acción **Abrir el último**.
- Estado de documentos del vehículo: selector de formato + una acción **Guardar…**.
- Informes de jornada del empleado seleccionado y legacy: selector + una acción **Guardar…**.
- El nombre Control №340 se unifica en los diálogos.
- Contenido/cálculos, DB/esquema, plan/fact, storage/backup, helpers de nombre y rutas de navegación no cambian.
- Stable/Latest sigue en v10.28-r3; r5 es Current Test.

**Stable / Latest:** **10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets sin cambios, prerelease=false, GitHub Latest; promoción Stable #47826029577 SUCCESS. **Stable anterior / rollback:** 10.28-r3.

## 10.28-r4 — arquitectura de duración
- Siete helpers de duración se movieron de `main.py` a `src/taxo/duration_values.py`.
- El acceso histórico `main.<name>` se conserva mediante import/re-export.
- `main.py`: 15.473 → **15.414** líneas.
- No cambian UI/lógica de negocio, DB/esquema, plan/fact, storage/backup, datos de usuario ni salidas oficiales ucranianas.
- Stable/Latest sigue en v10.28-r3; r4 es el Test anterior y r5 es Current Test.

## 10.28-r3 — arquitectura del horario de ruta
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` y `route_schedule_to_text` se movieron juntos a `src/taxo/route_schedule.py`;
- el acceso histórico `main.<name>` se conserva mediante import/re-export;
- `main.py`: 15.580 → 15.473 líneas; límite no-growth 15.473;
- el nuevo módulo no depende de Tk ni importa `main`;
- UI/lógica de negocio, DB/esquema, plan/real, almacenamiento/backup, datos de usuario y formularios oficiales ucranianos no cambian;
- Issue #290 sigue abierto para la modularidad más amplia.

## 10.28-r2 — nombre del PDF preparado
- sin sufijo de ID interno;
- formato: `<título>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- fecha antigua/no válida: `дата-невідома`;
- contenido, procedencia, catálogo/almacenamiento/índice, DB/esquema y plan/real no cambian;
- Issue #164 sigue abierto para la línea UX más amplia.

## 10.28-r2 — nombre del DOCX preparado
- el `snapshot_id` interno ya no aparece en el nombre sugerido;
- formato: `<título>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- fecha antigua/no válida: `дата-невідома`;
- las pantallas de exportación usan `created_at + edit_revision` verificados;
- snapshot/procedencia, store/index/catálogo, DB/esquema y contenido DOCX no cambian;
- Issue #164 sigue abierto.
## 10.27-r10 — nombre de la copia DOCX editable
- elimina `_edit` y `Taxo_document_edit.docx` visibles al usuario;
- origen conocido: `<nombre>_копія-для-редагування.docx`;
- fallback: `Підготовлений_документ_копія-для-редагування.docx`;
- contenido DOCX, snapshot, catálogo/almacenamiento, DB/esquema y plan/real no cambian;
- Issue #164 sigue abierto.

## 10.27-r9 — fallback del nombre del horario mensual simple
- para un solo empleado sin nombre ya no se propone `ID-...`;
- con número de personal: `працівник-<número-de-personal>`;
- sin nombre ni número de personal: `працівник-<Taxo-ID>`;
- no cambian los nombres de empleados con nombre ni las selecciones múltiples, los datos, PDF/XLSX, DB/esquema, plan/real o almacenamiento/copias;
- Issue #164 sigue abierto para la línea UX/nombres de informes más amplia.

## 10.27-r8 — nombre de Control №340
- nombre PDF sugerido: `Контроль_340_YYYY-MM_<nombre>.pdf`;
- ya no se sugiere `Аналіз_340_<nombre>_YYYY_MM.pdf`;
- no cambian cálculos, contenido PDF, selección conductor/mes, DB/esquema, plan/real, almacenamiento/backup;
- Issue #164 sigue abierto para la línea UX/nombres de informes más amplia.

## 10.27-r7 — nombre del informe de documentos del vehículo
- el nombre incluye fecha del informe, alcance de vehículos y alcance de estados;
- las cuatro combinaciones activo/todos × problemas/todos tienen nombres PDF/XLSX distintos y legibles;
- contenido/filtros, DB/esquema/business/storage/backup no cambian;
- Issue #164 sigue abierto para la línea UX/nombres de informes más amplia.

## 10.27-r6 — participantes en ventanas estrechas
- la ayuda de selección y la identidad de edición ajustan el texto al ancho real;
- la regresión live Tk cubre picker 760×520 y diálogo 520×240;
- las acciones principales siguen visibles y dentro del diálogo;
- DB/schema/business/storage y formularios oficiales ucranianos no cambian;
- Issue #556 sigue abierto para la aceptación manual más amplia de DPI/navegación.

## 10.27-r5 — nombre P-5 según alcance
- solo activos: `Табель_П5_YYYY-MM_активні-працівники.*`;
- todos los empleados: `Табель_П5_YYYY-MM_усі-працівники.*`;
- solo cambia el nombre sugerido; contenido P-5, plan/real, DB/almacenamiento/backup siguen iguales;
- Issue #164 sigue abierto para la línea UX más amplia.

## 10.27-r4 — protección al editar participantes
- antes de guardar rol/nota, Taxo vuelve a comprobar la orden activa;
- un diálogo antiguo no puede escribir en la orden anterior después de cambiar la selección del registro;
- se mantiene la cobertura existente de añadir/buscar/editar/eliminar/reabrir/preview/DOCX/PDF/JPG/backup→restore;
- sin cambios en DB/esquema, plan/real, almacenamiento ni snapshot congelado de participantes;
- Issue #553 está cerrado como completado tras la aceptación explícita del propietario.

Taxo incluye personal, conductores, plan/real de tiempo, rutas y hojas de ruta, órdenes, correspondencia, instrucciones/prácticas, vehículos y documentos, STOIR, tacógrafo analógico, informes, almacenamiento documental y backup/restore.

El catálogo unificado muestra archivos que pertenecen a sus módulos sin crear una segunda base física. OCR/IA sigue ANALYZE → PROPOSE → REVIEW → APPLY explícito.

## Localización
La UI runtime y los instaladores Windows/Windows 7 admiten uk/en/de/es/fr/ko/ja/zh-CN. La localización es solo de presentación: no reescribe silenciosamente valores canónicos persistidos, datos libres del usuario ni documentos oficiales ucranianos de salida.
