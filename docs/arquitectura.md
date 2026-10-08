# Arquitectura por capas

## Decisión

Se mantiene la arquitectura por capas definida en la Semana V y en el Issue #9. El principio aplicado es la separación de responsabilidades. Esta revisión precisa que backend no es sinónimo exclusivo de acceso a datos: comprende el procesamiento de solicitudes, la autorización, las reglas de negocio y la coordinación de la persistencia.

| Capa o componente | Responsabilidad | Dependencia |
| --- | --- | --- |
| Frontend | Pantallas, captura de datos y presentación de resultados. | Servicios expuestos por el backend. |
| Presentación del servidor / API | Recibir solicitudes y devolver respuestas; validar su estructura. | Autenticación y servicios de negocio. |
| Negocio | Reglas de productos, inventario, ventas, proveedores y reportes. | Acceso a datos y transacciones. |
| Acceso a datos | Consultas y escritura de entidades. | Base de datos. |
| Autenticación y autorización | Comprobar identidad, estado de cuenta y permisos. | Usuarios y roles almacenados de forma protegida. |
| Base de datos | Entidades, relaciones, restricciones e historial. | Gestor pendiente de elección. |

## Comunicación propuesta

En una implementación web, el frontend enviará solicitudes HTTPS con JSON a una API. El backend responderá con datos o errores y será responsable de todas las validaciones que protegen la información. El frontend puede validar campos para facilitar el uso, pero esa validación no sustituye la comprobación en el servidor.

Ejemplo conceptual: `POST /api/ventas` recibe identificadores de productos y cantidades. El backend consulta precios y stock, comprueba permisos y ejecuta en una transacción la venta, su detalle y la salida de inventario. La comprobación al escribir debe prevenir que dos ventas simultáneas consuman el mismo stock. Si falta inventario, no se confirma la operación; si falla una escritura, se revierte la transacción. El frontend muestra la confirmación o permite corregir la solicitud.

En escritorio, estas responsabilidades podrían comunicarse mediante llamadas entre módulos dentro de la misma aplicación. La elección de modalidad, lenguaje, framework y gestor se confirmará antes de implementar.

## Organización futura del código

| Carpeta propuesta | Contenido previsto |
| --- | --- |
| `frontend/` | Pantallas, formularios y cliente de servicios. |
| `backend/api/` | Puntos de entrada y respuestas. |
| `backend/negocio/` | Reglas y servicios del dominio. |
| `backend/datos/` | Repositorios y acceso a datos. |
| `database/` | Esquema, migraciones y datos de prueba. |
| `tests/` | Pruebas de reglas e integración. |

Estas carpetas representan el diseño previsto; no se incluyen directorios vacíos como si contuvieran módulos programados.

## Riesgos

Mezclar reglas en la interfaz dificulta las pruebas. La duplicación de validaciones de stock o escrituras separadas puede generar inconsistencias. Si crecen el volumen o la concurrencia, será necesario medir consultas y revisar índices y transacciones antes de cambiar la distribución del sistema.

Base: contenido técnico de la Semana V y el Issue #9, consolidado en esta nota y ampliado con la explicación de la comunicación. Revisión y aprobación pendientes en #9.
