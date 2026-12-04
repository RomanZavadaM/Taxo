# Visión general de Taxo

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


## Current Test 10.28-r4
r4 es un cambio solo de arquitectura de Issue #290. Las conversiones de duración ahora viven en `src/taxo/duration_values.py`; `main.py` baja de 15.473 a 15.414 líneas. UI/negocio, DB/esquema, plan/fact, storage/backup y formularios oficiales ucranianos no cambian. Stable/Latest sigue en 10.28-r3.
