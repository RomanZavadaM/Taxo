# Solución de problemas

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Si se guardó el archivo pero no se abrió, compruebe la ruta del mensaje. Ábralo desde esa carpeta o vuelva a intentarlo en el informe.

En el informe de documentos de vehículos, elija PDF o Excel y guarde. «Abrir último» recupera el último archivo guardado correctamente en esta ventana. Cambiar el formato o cancelar el guardado mantiene esa referencia.

Al cerrar o cancelar una ruta, un formulario de mantenimiento o reparación o un intervalo del tacógrafo con cambios, elija No para seguir editando o Sí para descartarlos.

Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.

**No inicia:** extraiga/instale el paquete completo; no ejecute START.bat desde ZIP.

**Workspace inaccesible:** compruebe ruta, permisos y bloqueo. En carpetas sincronizadas espere y evite uso paralelo.

**Falta una copia documental:** una ruta en DB no prueba que existan bytes. Compruebe almacenamiento gestionado y backup completo; sin fuente/backup no se puede reconstruir el original.

**Informe sin real:** plan y real son distintos; introduzca/confirme el real o use una opción explícita que permita plan.

**Idioma no cambia:** 10.27-r3 aplica el idioma guardado tras reiniciar.

**Idioma del instalador incorrecto:** reinicie el instalador y seleccione uno de ocho; el idioma de la aplicación se elige aparte.

Después de actualizar compruebe inicio, workspace, rol, documento de vehículo, día de parte, catálogo y backup/restore.

## Windows Defender / SmartScreen

Descargue las compilaciones listas solo desde el release Stable oficial y verifique SHA-256 con `SHA256SUMS_v10_29_r9.txt`. No desactive Defender ni SmartScreen globalmente. Si Windows bloquea o pone un archivo en cuarentena, verifique primero el checksum y revise **Seguridad de Windows → Historial de protección**. Omita una advertencia de SmartScreen solo para un archivo verificado del release oficial; si SHA-256 no coincide, no lo ejecute.

## macOS bloquea la aplicación

Extraiga completamente el ZIP. Si Gatekeeper bloquea `Taxo.app`, verifique que el paquete proceda del release Stable oficial y que el checksum coincida; después use **Control-clic → Abrir** o **Ajustes del Sistema → Privacidad y seguridad → Abrir igualmente**. No desactive globalmente la seguridad de macOS.

## Se movió la carpeta portable o parecen faltar datos

Mover la carpeta del programa no debe mover ni borrar el workspace, que se guarda por separado. Si después del traslado aparece una base vacía, no vuelva a introducir datos: compruebe primero el workspace seleccionado. Para trasladar datos a otro equipo use **Copia completa / traslado**.

## El backup no abre o falla el restore

No extraiga manualmente un backup sobre un workspace activo ni sustituya archivos SQLite individuales. Restaure desde Taxo a una carpeta nueva/vacía. Si el archivo está dañado, falla la integridad o falta un archivo gestionado necesario, deténgase y use otra copia verificada; Taxo informa estas pérdidas en lugar de ocultarlas.

## Logs y datos seguros para diagnóstico

Los logs técnicos están en la carpeta `Logs` del workspace; revise también `Taxo_errors.log` cuando haya un error. Normalmente bastan la versión de Taxo, SO/arquitectura, pasos exactos, texto/captura del error y el log correspondiente. No publique la base SQLite de trabajo, escaneos ni documentos personales en un issue público.
