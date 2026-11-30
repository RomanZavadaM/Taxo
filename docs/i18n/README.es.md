# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. Las comprobaciones finales exact-source de START, Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; el publisher #46474095549 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** Use r7 para probar el catálogo unificado y la nueva fuente de escaneos de tacógrafo; los enlaces Stable permanecen en r4.

## Novedades de r7

r7 añade **escaneos de tacógrafo** como fuente de solo lectura del catálogo unificado. Los bytes siguen en `Data/TachographScans`, los metadatos siguen siendo propiedad de la base de tacógrafo y la identidad estable es `discs.id`. «Abrir seleccionado» abre el escaneo existente; **«Ir al origen»** abre la pestaña Tacógrafo y enfoca el registro exacto sin iniciar reconocimiento automático ni cambiar intervalos/estado. «Mis carpetas» guarda solo la clave lógica `tachograph_scan:<id>`.

El modelo de backup no cambia: la base de tacógrafo se respalda como antes y los escaneos se incluyen cuando está activada la opción correspondiente del backup completo. Instrucciones/briefings y resultados preparados de plantillas no se duplican porque ya pasan por PaperDocuments/DocumentVault. STOIR no tiene un árbol de archivos propio; las hojas de ruta se aplazan hasta demostrar una relación persistente exacta archivo↔registro.

OCR/AI mantiene ANALYZE → PROPOSE → REVIEW antes de un APPLY explícito. No hay APPLY automático, fusión automática de duplicados ni reorganización física de archivos.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
