# Estado del producto Taxo

**Stable / Latest:** 10.27-r4, fuente exacta `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, GitHub Latest. **Current Test:** 10.27-r6, fuente exacta `5bf5b40001dc24d09600c4b0af9085038494cc64`, 8 assets, prerelease=true; publisher #47151689394 SUCCESS.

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
