# Super Colmado Mamajuaca

Sistema de gestión de inventario y ventas | Ingeniería de Software I, UAPA.

**Versión documental: 0.1.0 · Corte: 8 de octubre de 2026.**
Estado: análisis y diseño documentados; implementación y pruebas pendientes.

## Objetivo

Centralizar la información de productos, existencias, proveedores y ventas para facilitar el control del inventario y apoyar las decisiones del establecimiento.

## Problema que resuelve

El registro manual puede provocar diferencias de stock, pérdida de información y demoras al consultar productos. El sistema propuesto busca mantener las existencias actualizadas y conservar el historial de entradas, salidas y ventas.

## Funcionalidades principales previstas

- Usuarios: autenticación, roles Administrador y Encargado/Cajero, y gestión de cuentas.
- Productos: registro, búsqueda, modificación y desactivación con conservación del historial.
- Inventario: consulta de existencias, entradas, salidas y alertas de stock mínimo.
- Proveedores: registro, consulta y actualización de datos.
- Ventas: cálculo del total, comprobación de existencias y registro de venta con su detalle.
- Reportes: inventario y ventas por período.

Estas funciones están especificadas; esta versión todavía no contiene una aplicación ejecutable.

## Arquitectura seleccionada

Arquitectura por capas: presentación, lógica de negocio y acceso a datos. La autenticación y los permisos se comprobarán en el backend. La separación de responsabilidades facilita el mantenimiento y las pruebas. El gestor de base de datos y el lenguaje de implementación están pendientes de selección.

## Organización frontend / backend

| Parte | Responsabilidad |
| --- | --- |
| Frontend | Mostrar el inicio de sesión, catálogo, inventario, proveedores, ventas y reportes; capturar datos, hacer validaciones de formato y presentar resultados o errores. |
| Backend | Recibir solicitudes, comprobar identidad y permisos, aplicar reglas de negocio, calcular totales, validar existencias y coordinar operaciones de persistencia. |
| Acceso a datos y base de datos | Ejecutar consultas y transacciones; conservar relaciones, restricciones e historial. El frontend no accederá directamente a la base de datos. |

**Comunicación propuesta para una implementación web:** peticiones HTTPS a una API con mensajes JSON. Por ejemplo, el frontend enviaría `POST /api/ventas` con productos y cantidades. El backend comprobaría permisos, tomaría los precios desde los datos del sistema y validaría el stock. Guardaría venta, detalle y movimiento de inventario en una única transacción. Devolvería una confirmación o un error de stock insuficiente; el frontend actualizaría la pantalla. La operación debe volver a comprobar el stock al escribir, para evitar ventas simultáneas inconsistentes.

La API es una propuesta de diseño, no un servicio desplegado. Si se elige una aplicación de escritorio, la misma separación se conservará mediante llamadas entre módulos. Ver [arquitectura](docs/arquitectura.md).

## Herramientas utilizadas

| Herramienta | Uso en el proyecto |
| --- | --- |
| Git / GitHub | Historial de versiones, almacenamiento del proyecto y documentación. |
| GitHub Issues | Requisitos, tareas, riesgos y criterios de aceptación. |
| GitHub Projects | Tablero Kanban con estado, responsable, prioridad, tipo y fechas estimadas. |
| Visual Paradigm Online | Modelos UML elaborados durante la asignatura. |
| Markdown y PDF | Documentación técnica editable y evidencias académicas. |

## Documentación y evidencias

| Contenido | Archivo |
| --- | --- |
| Requisitos y trazabilidad consolidada | [docs/requisitos.md](docs/requisitos.md) |
| Modelos UML y revisión pendiente | [docs/uml.md](docs/uml.md) |
| Arquitectura y comunicación | [docs/arquitectura.md](docs/arquitectura.md) |
| Avance, riesgos y cuatro Issues seleccionados | [docs/seguimiento.md](docs/seguimiento.md) |
| Cinco avances o ajustes | [CHANGELOG.md](CHANGELOG.md) |
| Nota técnica de versión | [docs/nota-version-0.1.0.md](docs/nota-version-0.1.0.md) |
| Documentos originales, semanas III a VII | [docs/evidencias](docs/evidencias) |

## Estado actual y seguimiento

El tablero contiene diez tareas: **1 Backlog, 3 Por hacer, 3 En progreso, 3 En revisión y 0 Finalizado**. En progreso significa análisis técnico iniciado en usuarios, productos e inventario. Los criterios de aceptación de esos módulos todavía requieren programación y pruebas.

Se seleccionan para seguimiento técnico: [#2 Usuarios](../../issues/2), [#5 Inventario](../../issues/5), [#11 Revisión UML](../../issues/11) y [#12 Base de datos](../../issues/12). Permanecen abiertos.

- [Tablero Kanban](https://github.com/users/Thewifra/projects/1/views/2)
- [Tabla de las diez tareas](https://github.com/users/Thewifra/projects/1/views/1)
- [Issues del repositorio](https://github.com/Thewifra/Sistema-de-Gesti-n-de-Inventario/issues)

Las fechas de las tarjetas son estimaciones históricas, no fechas de terminación. Se revisarán al acordar el siguiente ciclo. Cerrar la entrega documental no implica completar los módulos.

## Control de cambios y próximo paso

Cada cambio debe vincularse a un Issue, describir su impacto, quedar registrado en un commit y reflejarse en la documentación y el tablero. Para próximos desarrollos se propone trabajar en ramas y revisar los cambios mediante pull requests antes de integrarlos en `main`.

Próximo paso técnico: corregir y revisar los modelos y la trazabilidad (#10 y #11), confirmar la arquitectura (#9) y elegir las tecnologías para producir el esquema relacional y su script (#12). Después se implementarán usuarios, productos e inventario, con pruebas documentadas.

**Responsable:** Jesús Moisés Payamps Torres (@Thewifra). Proyecto académico individual.
