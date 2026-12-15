# Registro de cambios y avances

## 0.2.0 - 2026-12-15

- Recuperación del componente RF-04 de movimientos de inventario de la Unidad V (revisión local `8b3b411`), con dominio, servicio y repositorio SQLite.
- Integración de la validación de stock en la estrategia Salida, conservando la excepción SaldoInsuficiente y las transacciones existentes.
- Seis pruebas unitarias y cinco de integración/contrato; GitHub Actions ejecuta las pruebas en push y pull request.
- Archivo VERSION y publicación automatizada de una etiqueta y release tras validar main. Alcance: componente de inventario, no aplicación completa.

## 0.1.0 - 2026-10-08

Primera versión documental controlada del sistema Super Colmado Mamajuaca. Los cinco registros describen avances del curso y su consolidación en esta versión; no representan cinco módulos implementados ni cinco commits históricos.

| N.º | Avance o ajuste | Resultado controlado | Evidencia |
| --- | --- | --- | --- |
| 1 | Consolidación de requisitos | Se reunieron el problema, las historias de usuario, RF/RNF y una trazabilidad con identificadores estables. La aprobación de criterios continúa pendiente. | `docs/requisitos.md`, evidencia Semana III e Issue #10. |
| 2 | Organización de los modelos UML | Se incorporó la evidencia original de casos de uso, clases, secuencia, comunicación y actividades; se registraron las correcciones pendientes de la secuencia de ventas. | `docs/uml.md`, evidencia Semana IV e Issue #11. |
| 3 | Precisión de la arquitectura | Se aclaró que el backend incluye negocio, autenticación y acceso a datos, y se documentó una comunicación web mediante HTTPS/JSON. | `README.md`, `docs/arquitectura.md`, evidencia Semana V e Issue #9. |
| 4 | Seguimiento técnico del avance | Se revisó el tablero de diez tareas y se seleccionaron cuatro Issues con riesgos, acciones y criterios de cierre. Se conservaron estados compatibles con el trabajo realizado. | `docs/seguimiento.md`, evidencias de semanas VI/VII e Issues #2, #5, #11 y #12. |
| 5 | Inicio del control de versiones documental | Se creó el README, se organizaron los documentos en el repositorio y se incorporaron este registro y la nota técnica 0.1.0. | `README.md`, `CHANGELOG.md` y `docs/nota-version-0.1.0.md`. |

## Pendiente para el siguiente ciclo

Revisar y aprobar requisitos/modelos, seleccionar tecnologías y gestor de datos, construir el esquema relacional, programar los módulos y ejecutar pruebas. La integración de documentos anteriores no acredita implementación ni aprobación por el cliente.
