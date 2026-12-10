# Solución de problemas

<!-- TAXO_RELEASE_STATE_START -->
> **Estado de la versión — 10.12.2026:** **Stable/Latest = v10.29-r8**, fuente exacta e inmutable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable con nombres limpios, prerelease=false, GitHub Latest. **Stable anterior / rollback = v10.29-r1**. Actualmente no hay un Current Test más nuevo. Publisher de promoción Stable #48631111429 / ejecución #159 SUCCESS; no se movieron el tag ni la fuente del producto y no se recompiló el producto. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integridad PASS. r8 es un paso de Issue #290 que conserva el comportamiento; UI, DB/esquema, plan/real, cálculos/informes, almacenamiento/copias, formularios oficiales y datos del usuario no cambian. Issues #164/#290/#556 siguen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**No inicia:** extraiga/instale el paquete completo; no ejecute START.bat desde ZIP.

**Workspace inaccesible:** compruebe ruta, permisos y bloqueo. En carpetas sincronizadas espere y evite uso paralelo.

**Falta una copia documental:** una ruta en DB no prueba que existan bytes. Compruebe almacenamiento gestionado y backup completo; sin fuente/backup no se puede reconstruir el original.

**Informe sin real:** plan y real son distintos; introduzca/confirme el real o use una opción explícita que permita plan.

**Idioma no cambia:** 10.27-r3 aplica el idioma guardado tras reiniciar.

**Idioma del instalador incorrecto:** reinicie el instalador y seleccione uno de ocho; el idioma de la aplicación se elige aparte.

Después de actualizar compruebe inicio, workspace, rol, documento de vehículo, día de parte, catálogo y backup/restore.

## Windows Defender / SmartScreen

Descargue las compilaciones listas solo desde el release Stable oficial y verifique SHA-256 con `SHA256SUMS_v10_29_r8.txt`. No desactive Defender ni SmartScreen globalmente. Si Windows bloquea o pone un archivo en cuarentena, verifique primero el checksum y revise **Seguridad de Windows → Historial de protección**. Omita una advertencia de SmartScreen solo para un archivo verificado del release oficial; si SHA-256 no coincide, no lo ejecute.

## macOS bloquea la aplicación

Extraiga completamente el ZIP. Si Gatekeeper bloquea `Taxo.app`, verifique que el paquete proceda del release Stable oficial y que el checksum coincida; después use **Control-clic → Abrir** o **Ajustes del Sistema → Privacidad y seguridad → Abrir igualmente**. No desactive globalmente la seguridad de macOS.

## Se movió la carpeta portable o parecen faltar datos

Mover la carpeta del programa no debe mover ni borrar el workspace, que se guarda por separado. Si después del traslado aparece una base vacía, no vuelva a introducir datos: compruebe primero el workspace seleccionado. Para trasladar datos a otro equipo use **Copia completa / traslado**.

## El backup no abre o falla el restore

No extraiga manualmente un backup sobre un workspace activo ni sustituya archivos SQLite individuales. Restaure desde Taxo a una carpeta nueva/vacía. Si el archivo está dañado, falla la integridad o falta un archivo gestionado necesario, deténgase y use otra copia verificada; Taxo informa estas pérdidas en lugar de ocultarlas.

## Logs y datos seguros para diagnóstico

Los logs técnicos están en la carpeta `Logs` del workspace; revise también `Taxo_errors.log` cuando haya un error. Normalmente bastan la versión de Taxo, SO/arquitectura, pasos exactos, texto/captura del error y el log correspondiente. No publique la base SQLite de trabajo, escaneos ni documentos personales en un issue público.


## Stable 10.29-r8 — actualización

- Stable/Latest es **v10.29-r8**, fuente exacta `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, con 8 assets canónicos.
- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.
- Los nombres de los assets Stable en GitHub usan el formato limpio `Taxo_v10_29_r8_...`, pero los **ZIP portables** publicados todavía crean, al extraerse, una carpeta superior con `candidate_r8` en el nombre. Es un problema conocido de empaquetado de 10.29-r8 detectado por la auditoría final de release-readiness; `Taxo.exe` / `Taxo.app` siguen informando la versión 10.29-r8.
- Los datos del workspace quedan fuera del release. Haga backup antes de actualizar; 10.29-r8 no requiere migración de datos.
