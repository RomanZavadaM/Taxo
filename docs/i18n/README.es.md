# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `61cf2e6f7cbf28fe8673d02825f204b5d388586e`. Las comprobaciones exact-main de Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; el publisher #46418443473 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** Use r5 para probar el nuevo catálogo unificado de documentos; los enlaces de descarga Stable permanecen intencionadamente en r4.

## Novedades de r5

El catálogo unificado de Documentos ahora indexa en modo solo lectura tres fuentes existentes sin mover ni duplicar archivos:

- correspondencia y adjuntos gestionados verificados;
- documentos de empleados de `employee_documents`;
- documentos de vehículos de `vehicle_documents`.

Los módulos de origen siguen siendo propietarios de archivos y metadatos. Las relaciones usan ID estables de Taxo en lugar de adivinar por nombres. Las copias gestionadas de vehículos se validan por tamaño/SHA256, los adjuntos de correspondencia usan su control de integridad existente y «Mis carpetas» guarda solo membresía lógica. r5 no activa OCR/AI APPLY, fusión automática de duplicados ni reorganización física de archivos.

Stable r4 mantiene además el modelo TCC flexible: una persona puede estar asignada a varios vehículos; un vehículo puede tener 0, 1 o varias personas TCC; un vehículo sin persona sigue apareciendo en el informe y se exporta con el campo de persona vacío.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
