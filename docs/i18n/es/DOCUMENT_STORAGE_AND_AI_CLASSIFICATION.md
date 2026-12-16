# Almacenamiento de documentos e IA

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

La ruta del último informe se conserva mientras la ventana siga abierta. Volver a abrirlo no crea una entrada en el catálogo. Guarde el archivo en una carpeta incluida en las copias de seguridad. Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

Taxo usa un catálogo lógico sobre varios almacenes propietarios; no mueve todos los archivos a una carpeta o base nueva.

Fuentes actuales: PaperDocuments/DocumentVault, órdenes, correspondencia, documentos de empleados, documentos de vehículos, escaneos de tacógrafo y documentos STOIR de eventos/solicitudes. Los IDs estables identifican registros.

**Abrir seleccionado** abre el archivo verificado. **Ir al origen** abre el módulo y registro exactos. «Mis carpetas» guarda referencias, no copias.

Las copias gestionadas conservan información de origen pertinente, tamaño y SHA-256. Una ruta no vacía no demuestra que existan bytes. Archivar no elimina silenciosamente una copia.

Flujo IA/OCR permitido: ANALYZE → PROPOSE → REVIEW → APPLY explícito. Están desactivados APPLY automático, fusión silenciosa, sobrescritura y reordenación física.

El backup completo incluye todas las familias gestionadas y comprueba los archivos.
