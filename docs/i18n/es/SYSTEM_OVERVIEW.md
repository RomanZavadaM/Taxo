# Visión general de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 04.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r4**, fuente exacta `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS. r4 es solo arquitectura: los helpers de duración se movieron a `src/taxo/duration_values.py`; no cambian comportamiento de usuario, DB/esquema, plan/fact, storage/backup, datos ni formularios oficiales ucranianos.
<!-- TAXO_RELEASE_STATE_END -->

Taxo es un sistema de escritorio para una empresa de transporte. Reúne personal, vehículos, horarios, tiempo de trabajo, hojas de ruta, órdenes, correspondencia, instrucciones, documentos, mantenimiento, tacógrafo, informes y copias de seguridad.

## Módulos
1. **Personal** — fichas, roles con fechas, documentos, vigencias, planificación, partes e informes.
2. **Conductores y tiempo** — plan/real, turnos divididos, conducción/trabajo/descanso, registro de 60 días y certificados de actividad.
3. **Vehículos** — fichas, odómetro, documentos, copias gestionadas, control local y asignaciones TCC.
4. **Operaciones** — rutas, hojas de ruta, pares conductor–vehículo, órdenes y participantes.
5. **Documentos** — plantillas, DOCX/PDF preparados, revisiones, firma en papel, escaneos opcionales, carpetas lógicas y catálogo unificado de fuentes.
6. **Correspondencia** — entrada/salida, numeración, adjuntos, hechos reales de envío/recepción, plazos, casos y cadenas.
7. **Instrucciones y prácticas** — programas, planificación, listas, documentos y evidencia separada de realización.
8. **STOIR** — mantenimiento/reparación, solicitudes y archivos gestionados.
9. **Tacógrafo** — discos analógicos, candidatos reconocidos, verificación manual e informes.
10. **Backup** — copia ligera y migración/restauración completa.

## Almacenamiento
Programa y datos están separados. El workspace contiene SQLite, copias gestionadas, escaneos, Output, backups, archivos y logs.

## Localización
10.27-r3 añade UI display-only para uk/en/de/es/fr/ko/ja/zh-CN. El ucraniano sigue siendo canónico en los valores persistidos. Los formularios oficiales ucranianos no se traducen de forma silenciosa.

## Límite de seguridad
Las sugerencias automáticas y el reconocimiento deben verificarse por una persona. Datos de registros, datos operativos locales y copias almacenadas mantienen propietarios separados.

## Stable 10.28-r3 — límite de arquitectura
Los helpers de horario de ruta/tiempo pertenecen ahora a `src/taxo/route_schedule.py`; el acceso histórico `main.<name>` se conserva mediante import/re-export. Los nombres sugeridos de DOCX/PDF de r1/r2 son legibles y no muestran IDs internos. DB/esquema, plan/fact, workspace/almacenamiento, datos de usuario y formularios oficiales ucranianos no cambian.


## Current Test 10.28-r4 — límite de arquitectura
Las conversiones de duración ahora pertenecen a `src/taxo/duration_values.py`; el acceso histórico `main.<name>` se conserva. `main.py` tiene 15.414 líneas. UI/negocio y contratos de datos/almacenamiento no cambian.
