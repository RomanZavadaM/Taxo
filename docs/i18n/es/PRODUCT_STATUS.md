# Estado del producto Taxo

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r4, fuente exacta del producto `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets canónicos, prerelease=true; publisher #47074674630 correcto. La protección r4 de Issue #553 está integrada; todavía requiere aceptación manual del propietario.

Taxo incluye personal, conductores, plan/real de tiempo, rutas y hojas de ruta, órdenes, correspondencia, instrucciones/prácticas, vehículos y documentos, STOIR, tacógrafo analógico, informes, almacenamiento documental y backup/restore.

El catálogo unificado muestra archivos que pertenecen a sus módulos sin crear una segunda base física. OCR/IA sigue ANALYZE → PROPOSE → REVIEW → APPLY explícito; no hay APPLY automático, fusión silenciosa ni reordenación física.

Las asignaciones TCC son many-to-many y permanecen separadas de la asignación operativa conductor↔vehículo.

## 10.27-r4 — protección al editar participantes
- antes de guardar rol/nota, Taxo vuelve a comprobar la orden activa;
- un diálogo antiguo no puede escribir en la orden anterior después de cambiar la selección del registro;
- se conserva la cobertura existente de añadir/buscar/editar/eliminar/reabrir/preview/DOCX/PDF/JPG/backup→restore;
- sin cambios de DB/esquema, plan/real, almacenamiento ni snapshot congelado de participantes;
- Stable sigue en 10.27-r1.

## 10.27-r3
- release exacto: `v10.27-r3`, START 1875/1875 + Windows/Win7/macOS + Defender/integridad PASS;
- Stable permanece 10.27-r1 hasta aprobación explícita del propietario.
- UI: uk/en/de/es/fr/ko/ja/zh-CN;
- selector persistente, efectivo tras reiniciar;
- mapeo display↔canonical para listas persistidas;
- instaladores Windows/Windows 7 en ocho idiomas;
- documentación actual en todos los idiomas;
- Stable permanece 10.27-r1 hasta aprobación explícita.
