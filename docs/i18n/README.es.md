# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es un sistema de escritorio para empresas de transporte: personal y vehículos, horarios y jornada laboral, hojas de ruta, órdenes, documentos, correspondencia, mantenimiento, informes, declaraciones TCC de transporte y copias de seguridad.

## Estado actual

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 archivos canónicos, fuente exacta del producto `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, 8 archivos canónicos, destino inmutable exacto de producto/tag `8fd14f9a1fea053176e7d71422e79eb95cea7b90`. START exact-source pasó 1835/1835; Windows, Windows 7 y macOS Intel/ARM, además de Defender/integridad de Windows/Win7, pasaron; publisher #46639423269 terminó con éxito.

**Stable / Latest sigue siendo v10.26-r4.** r10 es el primer cambio de arquitectura sin cambio de comportamiento del Issue #290; los enlaces Stable permanecen intencionadamente en r4.

## Novedades de r10

r10 no añade nueva lógica de negocio. Mueve el bloque de odómetro/kilometraje de la hoja de ruta desde el `main.py` monolítico a `src/taxo/waybill_odometer.py`.

- `main.py`: 15.738 → 15.617 líneas;
- el módulo gestiona el análisis de odómetro/distancia planificada, previsión/visualización, avisos de coherencia y lectura/escritura de valores;
- los nombres existentes `main.<function>` siguen disponibles mediante imports de compatibilidad;
- el nuevo módulo no depende de Tk ni de `main`;
- un regression guard fija la propiedad y un presupuesto de no crecimiento posterior al extraction;
- schema, plan/fact, archivos de usuario, backups y Stable no cambian.

Issue #289 se cerró como completado tras un nuevo inventario post-r9. Los archivos generados en `Output` siguen sin ser fuentes del catálogo solo por existir. OCR/AI mantiene ANALYZE → PROPOSE → REVIEW antes de un APPLY explícito.

## Estado de idiomas

La **interfaz de Taxo está actualmente en ucraniano**. No existe un selector de idioma de la interfaz en tiempo de ejecución. El instalador de Windows admite ucraniano e inglés. Esta página es una traducción al español de la documentación/README, no una interfaz española de la aplicación.

## Descargas — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release completo](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Datos y documentación

Guarde las bases de datos y documentos en un espacio de trabajo separado y haga una copia antes de actualizar. Las bases de datos del usuario, escaneos y documentos personales no forman parte del release.

[Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Inicio rápido (ucraniano)](../guides/QUICK_START.md) · [Historial de versiones](../releases/RELEASE_INDEX.md)

El desarrollo/recovery comienza con [START_HERE.md](../../START_HERE.md). El README ucraniano y el estado real de GitHub son la referencia principal.

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
