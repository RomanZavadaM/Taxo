# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `a4e135f5a620b131d981649090dd31f7da731103`. START exact-source pasó 1823/1823; Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; publisher #46495365505 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** Use r8 para probar documentos reales de eventos de mantenimiento/reparación STOIR dentro del catálogo unificado; los enlaces Stable permanecen en r4.

## Novedades de r8

r8 añade un dominio de archivos real, propiedad de STOIR, para archivos que el usuario adjunta a un evento de mantenimiento/reparación ya registrado: acta, protocolo/conclusión, factura/albarán, foto del trabajo/estado u otro documento STOIR. Los bytes se copian a `Data/STOIRDocuments`; los metadatos y el ID estable viven en la tabla `vehicle_maintenance_documents` de la base principal existente. El archivo original seleccionado no se mueve ni se elimina.

El catálogo unificado añade una sola fuente de solo lectura, `stoir_document`. «Abrir seleccionado» abre el archivo almacenado tras comprobar su integridad; **«Ir al origen»** abre STOIR en el vehículo y evento exactos. «Mis carpetas» conserva solo `stoir_document:<id>`. El backup/restore completo del workspace incluye estos archivos y verifica tamaño/SHA-256.

Los archivos generados en `Output` — hojas de ruta, formularios de confirmación de actividad, informes, horarios y otras salidas PDF/DOCX — no son fuentes del catálogo solo porque Taxo los genere. Los protocolos OTK siguen siendo documentos del vehículo; los escaneos de papel devueltos siguen en DocumentVault; los adjuntos de solicitudes de reparación quedan fuera de este slice r8.

OCR/AI mantiene ANALYZE → PROPOSE → REVIEW antes de un APPLY explícito. No hay APPLY automático, fusión automática de duplicados ni reorganización física de archivos fuente.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
