# Modelo de datos y almacenamiento

<!-- TAXO_RELEASE_STATE_START -->
> **[Versión estable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Versión anterior 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

La ruta del último informe se conserva mientras la ventana siga abierta. Volver a abrirlo no crea una entrada en el catálogo. Guarde el archivo en una carpeta incluida en las copias de seguridad. Haga una copia de seguridad de la carpeta de trabajo antes de actualizar. El esquema de la base de datos no cambia y no se requiere migración.

Taxo separa código y datos de usuario. Los registros de negocio viven en bases del workspace; las copias de archivos se guardan en subdirectorios gestionados y se enlazan mediante IDs estables.

Áreas principales: empresa/configuración; empleados, roles, documentos, horarios, ausencias y hechos; conductores, rutas, hojas de ruta y odómetro; vehículos, documentos y TCC; órdenes; correspondencia; instrucciones/prácticas; eventos y solicitudes STOIR; tacógrafo.

Documentos de empleados/vehículos, PaperDocuments/DocumentVault, adjuntos, escaneos y archivos STOIR siguen perteneciendo a sus módulos. El catálogo común referencia, no duplica bytes. Los archivos generados en Output no se convierten automáticamente en fuentes.

Una copia completa incluye bases y familias gestionadas y verifica integridad al restaurar. La elección de idioma es una configuración; los valores canónicos siguen en ucraniano y una opción traducida se convierte al valor canónico antes de guardar.
