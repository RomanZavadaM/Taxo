# Administración de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

En Windows, extraiga todo el ZIP portátil en otra carpeta y ejecute Taxo.exe. Windows 7 tiene su propia versión. En Mac elija arm64 para Apple Silicon o x86_64 para Intel.

Al cerrar o cancelar una ruta, un formulario de mantenimiento o reparación o un intervalo del tacógrafo con cambios, elija No para seguir editando o Sí para descartarlos.

- Se restauraron los accesos directos **Parte de horas / Horarios / Informes**; **Empleados → Registro / Planificación / Parte / Informes** sigue disponible como ruta adicional.

El workspace contiene todos los datos mutables y debe estar separado del programa. Puede ser local, SMB/NAS o sincronizado; solo una instancia debe poseerlo según el bloqueo.

En carpetas cloud no trabaje simultáneamente desde dos equipos.

Use backups ligeros regulares y copias completas periódicas. Antes de actualizar, importar masivamente o corregir en bloque, haga copia. Restore debe comprobar bases y archivos, no solo rutas.

Actualizar el programa no sustituye el workspace. Después revise inicio, workspace, personal, documentos de vehículo, parte, catálogo y backup.

10.27-r3 guarda la locale de UI como ajuste; cambiar idioma no migra ni traduce la base.

Use solo releases oficiales y verifique SHA-256. Los paquetes Windows/Win7 pasan controles malware/integridad. Nuevas dependencias deben cumplir licencias; PyMuPDF/fitz está prohibido.
