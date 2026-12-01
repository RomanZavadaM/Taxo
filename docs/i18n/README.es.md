# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `c2e3b26c0c7a172ce697886930f8a5135eebe722`. START exact-source pasó 1831/1831; Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; publisher #46610755341 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** Use r9 para probar fotos/documentos reales vinculados a solicitudes STOIR exactas de avería/reparación; los enlaces Stable permanecen en r4.

## Novedades de r9

r9 añade un dominio source-owned para archivos de una solicitud exacta: fotos de avería/daño, acta/lista de defectos, diagnóstico/conclusión, presupuesto/factura y otros documentos. Los bytes viven en `Data/STOIRDocuments/request_<request_id>`; los metadatos e IDs estables viven en la tabla existente `vehicle_repair_request_documents`. Los originales se copian, no se mueven ni eliminan.

El catálogo añade la fuente de solo lectura `stoir_request_document`. «Abrir seleccionado» abre el archivo verificado; **«Ir al origen»** abre el vehículo y la solicitud exactos. «Mis carpetas» conserva solo `stoir_request_document:<id>`. Backup/restore incluye y verifica estos archivos.

r9 continúa la modularización: almacenamiento en `stoir_request_documents.py`, diálogos de documentos STOIR en `stoir_documents_ui.py` y conexión de función separada. `main.py` solo cambió la versión y el UI grande de mantenimiento se redujo.

Los archivos generados en `Output` siguen sin ser fuentes del catálogo solo por existir. OCR/AI mantiene ANALYZE → PROPOSE → REVIEW antes de un APPLY explícito.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
