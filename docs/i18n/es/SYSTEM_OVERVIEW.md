# Visión general de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de versión — 06.12.2026:** Stable/Latest es **v10.28-r3**. Current Test es **v10.28-r8**, fuente exacta `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets; START 1931/1931, Windows/Windows 7/macOS Intel+ARM y Defender/integridad están PASS; publisher #47681414488 SUCCESS. r8 corrige un recorte confirmado en el informe **«Estado de documentos del vehículo»** con viewport pequeño, colocando fecha, filtros, resumen y acciones en filas separadas. Los datos del informe, el contenido PDF/XLSX, DB/esquema, plan/fact, el helper de nombre y storage/backup no cambian. Issue #556 sigue OPEN para DPI físico/manual y una aceptación UI más amplia.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r8 — informe de documentos del vehículo en viewport pequeño

En **«Estado de documentos del vehículo»**, la fecha, los dos filtros, el resumen y las acciones usan ahora filas separadas, por lo que los controles confirmados siguen siendo accesibles en el viewport de estrés Tk determinista de 900×540. No cambian los datos, las reglas de vencimiento, el contenido PDF/XLSX, el helper de nombre ni storage; #556 sigue abierto para DPI físico y una aceptación UI manual más amplia.


## Current Test 10.28-r6 — guardado unificado de informes

Para P-5, **Estado de documentos de vehículos** y los informes de jornada, primero se elige **PDF — para imprimir** o **Excel — para editar**, y después se usa una sola acción **Guardar…**. En P-5, **Abrir el último** abre el último archivo del formato seleccionado. Los diálogos usan de forma coherente «Control №340». El contenido y los cálculos no cambian.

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


## Historical Test 10.28-r4 — límite de arquitectura
Las conversiones de duración ahora pertenecen a `src/taxo/duration_values.py`; el acceso histórico `main.<name>` se conserva. `main.py` tiene 15.414 líneas. UI/negocio y contratos de datos/almacenamiento no cambian.
