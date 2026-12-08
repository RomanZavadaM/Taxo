# Tacógrafo

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 08.12.2026:** **Stable/Latest = v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets Stable con nombres limpios. **Current Test = v10.29-r5**, fuente exacta e inmutable `f56c4dce5976874676e739f78ab06ea792509819`, 8 assets, prerelease=true; START **1983/1983 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS; publicación #48155254833 / ejecución #155 SUCCESS. r5 es un paso acotado de Issue #290 que conserva el comportamiento: `parse_hours`, `duration_minutes`, `segment_duration` y `_interval_overlap_minutes` se trasladaron de `main.py` a `src/taxo/clock_durations.py`; `main.py` 15.041 → 15.018 líneas. La UI, DB/esquema, plan/hecho, cálculos y contenido de informes, almacenamiento/copia de seguridad, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Taxo admite escaneos de discos analógicos como dominio fuente separado.

Flujo: elegir conductor/vehículo/fecha → añadir/abrir escaneo → usar reconocimiento solo como candidato → revisar/editar intervalos → confirmar → usar informes/estadísticas.

El escaneo se almacena con ID estable; el catálogo lo muestra read-only y puede navegar al registro exacto.

El reconocimiento automático no es un hecho confirmado. Debe verificarse antes de usarlo en análisis de tiempo. Base de tacógrafo y bytes de escaneo participan en backup según las reglas establecidas.

## Stable 10.29-r1 — actualización

- Stable/Latest es **v10.29-r1**, fuente exacta `f91b204013de3eed8ce475dd88cfb422e39dffdf`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los paquetes Stable publicados usan nombres limpios `Taxo_v10_29_r1_...` sin el marcador interno `candidate`. Los 7 assets ZIP/EXE/START no se recompilaron y conservan los mismos asset ID/SHA-256; solo se actualizó el manifiesto checksum para los nuevos nombres.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r1 no requiere migración de datos.
