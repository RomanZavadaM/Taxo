# Estado del producto Taxo

**Stable / Latest:** 10.27-r4, fuente exacta del producto `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets canónicos sin cambios, prerelease=false, GitHub Latest. START 1876/1876, Windows/Win7/macOS y Defender/integridad PASS; publisher de promoción #47096686322 correcto. **Current Test:** no existe un prerelease separado más reciente. Stable anterior / rollback: v10.27-r1.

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
