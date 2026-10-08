# Nota técnica de versión 0.1.0

**Sistema:** Super Colmado Mamajuaca.  
**Fecha:** 8 de octubre de 2026.  
**Tipo:** línea base documental de análisis y diseño.  
**Responsable:** mantenedor del repositorio.  
**Rama:** `main`.

## Contenido de la versión

README con objetivo, problema, funciones, arquitectura, herramientas y estado; organización frontend/backend; requisitos y trazabilidad consolidada; índice de modelos UML; definición de arquitectura; seguimiento de diez tareas; selección de cuatro Issues; registro de cinco avances y contenido técnico de semanas III a VII y cinco figuras UML originales.

## Cambios controlados

Se incorpora la documentación al historial Git del repositorio y se organiza por propósito. Se precisan las responsabilidades del backend, la comunicación propuesta con el frontend y el alcance real de la entrega. El registro `CHANGELOG.md` resume cinco avances. La incorporación inicial agrupa material anterior; no se atribuyen retrospectivamente commits a las semanas del curso.

## Verificación realizada

Se cotejaron los documentos previos con los Issues y el estado del tablero. La revisión identifica documentación disponible y criterios pendientes. Esta versión no incluye código ejecutable, esquema SQL implementado ni resultados de pruebas de software. Los casos de inventario son resultados esperados, todavía no resultados observados.

## Aspectos pendientes

1. Revisar y aprobar la matriz de requisitos y su correspondencia final con los Issues (#10).
2. Corregir y revisar los modelos UML, especialmente el flujo de stock insuficiente y la intervención de Inventario (#11).
3. Confirmar la arquitectura y las tecnologías de implementación (#9).
4. Diseñar el modelo relacional, seleccionar el gestor y escribir el script de base de datos (#12).
5. Programar usuarios, productos, inventario, proveedores, ventas y reportes; integrar y ejecutar pruebas (#2, #3, #5, #6, #7 y #8).
6. Ajustar las fechas estimadas del siguiente ciclo y validar las reglas con el interesado.

## Próximo paso técnico

Resolver las revisiones de requisitos y UML, confirmar la arquitectura y crear el modelo relacional con claves, restricciones y datos de prueba. Esa base permitirá implementar usuarios, productos y movimientos con validaciones y transacciones. El avance se comprobará mediante un escenario integrado: registrar un producto, ingresar unidades, efectuar una salida válida y rechazar una salida que supere las existencias.

## Limitaciones y recuperación

La versión 0.1.0 es documental y no apta para operar ventas reales. El nombre identifica el alcance del documento; no implica una publicación de GitHub Releases ni una etiqueta Git. El commit del repositorio identifica la versión controlada y permite consultar o recuperar los archivos de ese punto sin borrar el historial posterior.
