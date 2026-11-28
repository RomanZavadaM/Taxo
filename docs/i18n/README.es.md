# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo es una aplicación de escritorio para empresas de transporte: personal y vehículos, turnos y tiempo de trabajo, hojas de ruta, órdenes, documentos, mantenimiento, informes y copias de seguridad.

## Stable anterior 10.24-r3

**10.24-r3 fue promovida a Stable/Latest por decisión explícita del propietario el 23 de noviembre de 2026.** Incluye todas las funciones aceptadas de 10.23-r4 y la línea de correspondencia r1–r3 terminada: registros Entrada/Salida, numeración segura, adjuntos controlados, búsqueda, fecha/calendario, tablas ordenables, ficha del correo y acciones para crear, responder, gestionar adjuntos y abrir documentos. Una fecha de envío vacía no significa «enviado».

37 rutas UI live estrictas comprueban visibilidad, posición en pantalla, usabilidad y activación. START, Windows, Windows 7 y macOS Intel/Apple Silicon superaron las pruebas; Windows/Win7 también superaron Defender e integridad. La cobertura completa (#556) y la auditoría integral más amplia de órdenes (#553) siguen abiertas.

## Descargas

**Stable / Latest: [Taxo 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).** Versión estable anterior: [10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).

Windows 10/11 x64 · Windows 7 SP1 x64 · macOS Intel / Apple Silicon · [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.24-r9/Taxo_v10_24_candidate_r9_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.24-r9/SHA256SUMS_v10_24_r9.txt)

**Stable / Latest:** [Taxo 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), 8 archivos, fuente exacta `e3770aa72b0744eee192979a2e569651bac4f257`. Las protecciones de documentos de vehículos y backup/restore forman ahora parte de la versión estable.


**Current Test:** [Taxo 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), 8 archivos, fuente exacta `020d507ba40f565eb2e225d8dcb538188a3909a0`. r9 añadió una asignación empleado↔vehículo propia de la declaración TCC e independiente del conductor operativo. r10 hace atómica la aplicación de XLSX estatales/Diia: datos del empleado, perfil militar, documentos, fuente bruta y conciliación se guardan juntos, incluida la creación de una ficha nueva; cualquier fallo revierte todo. Stable sigue siendo 10.24-r9.

Guarde bases y documentos en una carpeta de trabajo separada y haga una copia antes de actualizar. [Manual de usuario (ucraniano)](../guides/USER_MANUAL.md) · [Quick Start](../guides/QUICK_START.md)

Desarrollo: [START_HERE.md](../../START_HERE.md).

Copyright © 2026 Roman Zavada (Роман Завада). Todos los derechos reservados. [LICENSE](../../LICENSE.md).
