# Requisitos y trazabilidad

## Base y alcance

Consolidación de la Actividad III, los modelos de la Actividad IV y los Issues existentes. El caso académico utiliza una entrevista simulada. Esta versión introduce identificadores estables para facilitar el seguimiento; la matriz queda sujeta a revisión en #10.

| ID | Requisito | Prioridad | Criterio propuesto de aceptación | Issue |
| --- | --- | --- | --- | --- |
| RF-01 | Gestionar usuarios y roles. | Alta | Impedir acceso administrativo sin sesión y rechazar usuarios duplicados; conservar el historial al desactivar. | #2 |
| RF-02 | Gestionar productos. | Alta | Guardar y consultar un producto válido; rechazar código repetido, precio negativo y campos obligatorios vacíos. | #3 |
| RF-03 | Consultar existencias. | Alta | Mostrar el saldo de cada producto y detectar cantidades menores o iguales al mínimo configurado. | #5 |
| RF-04 | Registrar entradas y salidas. | Alta | Una entrada de 5 sobre 10 produce 15; una salida de 4 sobre 10 produce 6; una salida de 4 sobre 3 se rechaza sin modificar el saldo. | #5 |
| RF-05 | Gestionar proveedores. | Media | Registrar, buscar y modificar un proveedor; desactivarlo sin borrar relaciones históricas. | #6 |
| RF-06 | Registrar ventas. | Media | Comprobar stock y calcular el total; registrar venta, detalle y salida en una transacción; evitar registros parciales ante error. | #7 |
| RF-07 | Generar reportes de inventario y ventas. | Media funcional / baja de implementación | Mostrar existencias y ventas por fechas; comprobar sus totales con un conjunto conocido de datos. | #8 |

La matriz original concentraba cinco RF en productos, consulta de inventario, movimientos, proveedores y reportes. Usuarios y ventas se integran aquí desde los Issues y el modelado ya existentes; no se presentan como funcionalidades nuevas implementadas.

## Requisitos no funcionales

| ID | Requisito | Verificación prevista |
| --- | --- | --- |
| RNF-01 | Seguridad y autorización. | Probar acceso sin sesión, rol incorrecto y cuenta inactiva; proteger credenciales y comprobar permisos en backend. |
| RNF-02 | Integridad y conservación del historial. | Usar restricciones y transacciones; verificar que un fallo no deje ventas o movimientos parciales. |
| RNF-03 | Usabilidad. | Revisar con el usuario el flujo de búsqueda, registro de venta y respuesta a errores; pendiente de validación. |
| RNF-04 | Rendimiento. | Definir volumen de datos y tiempo objetivo antes de medir; la frase original "rápidamente" no fija un umbral comprobable. |
| RNF-05 | Mantenibilidad. | Separar presentación, negocio y datos; comprobar que una modificación de interfaz no replique reglas de inventario. |

## Historias de usuario base

1. Como encargado, quiero gestionar productos para mantener organizado el catálogo.
2. Como encargado, quiero consultar existencias para detectar productos con pocas unidades.
3. Como encargado, quiero registrar entradas y salidas para mantener actualizado el inventario.
4. Como encargado, quiero registrar y consultar proveedores para organizar el abastecimiento.
5. Como administrador, quiero consultar reportes de inventario y ventas para apoyar decisiones.

## Relación con los modelos

Los casos de uso relacionan Administrador y Encargado/Cajero con las funciones; el modelo de clases reúne Usuario, Producto, Inventario, Proveedor y Venta. Los diagramas de secuencia, comunicación y actividades representan el registro de ventas. Antes del diseño físico se revisará el detalle de ventas y los movimientos, conforme a #12.

Fuente: Actividad III del participante, consolidada en esta página. Pendiente: aprobar esta correspondencia en #10 y los modelos en #11.
