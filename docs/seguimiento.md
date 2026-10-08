# Seguimiento técnico - Semana VIII

Fecha de corte: 8 de octubre de 2026. Responsable: mantenedor del repositorio.

## Cuatro Issues seleccionados

| Issue | Tipo / motivo | Estado del tablero | Acción siguiente y criterio de cierre |
| --- | --- | --- | --- |
| [#2 Gestión de usuarios](https://github.com/Thewifra/Sistema-de-Gesti-n-de-Inventario/issues/2) | Riesgo de acceso no autorizado. | En progreso (análisis) | Implementar autenticación y permisos; documentar pruebas de sesión ausente, rol incorrecto, cuenta inactiva y usuario duplicado. |
| [#5 Control de inventario](https://github.com/Thewifra/Sistema-de-Gesti-n-de-Inventario/issues/5) | Riesgo de stock negativo o movimientos duplicados. | En progreso (análisis) | Implementar validación y transacciones; ejecutar los cuatro casos preparados y comprobar que no queden escrituras parciales. |
| [#11 Revisión de diagramas UML](https://github.com/Thewifra/Sistema-de-Gesti-n-de-Inventario/issues/11) | Mejora de coherencia del diseño. | En revisión | Corregir alternativa de stock insuficiente y mensajes de Inventario; comprobar nombres y trazabilidad y guardar nueva exportación. |
| [#12 Diseño de la base de datos](https://github.com/Thewifra/Sistema-de-Gesti-n-de-Inventario/issues/12) | Tarea pendiente que condiciona la implementación. | Por hacer | Elegir gestor y producir esquema, claves, restricciones y script con datos de prueba; revisar integridad. |

Los cuatro Issues permanecen abiertos. Una incidencia abierta no equivale necesariamente a un error de programación: también representa un riesgo, una mejora o una tarea.

## Estado final del tablero

| Columna | Cantidad | Tareas |
| --- | --- | --- |
| Backlog | 1 | #8 Generación de reportes. |
| Por hacer | 3 | #6 Proveedores; #7 Ventas; #12 Base de datos. |
| En progreso | 3 | #2 Usuarios; #3 Productos; #5 Inventario. |
| En revisión | 3 | #9 Arquitectura; #10 Requisitos; #11 UML. |
| Finalizado | 0 | Ninguna de las diez tareas cumple todavía todos sus criterios de cierre. |

Se comprobó el estado del proyecto frente a los entregables y listas de seguimiento. Los tres módulos En progreso tienen análisis técnico documentado; la implementación y las pruebas están pendientes. Los tres documentos En revisión tienen contenido disponible, pero aún requieren correcciones o aprobación. No corresponde completar tareas por el solo hecho de terminar la asignatura.

[Tablero Kanban](https://github.com/users/Thewifra/projects/1/views/2) · [Tabla de tareas](https://github.com/users/Thewifra/projects/1/views/1)

Las fechas estimadas previas se conservan como referencia de planificación; las vencidas reflejan pendientes, no entregas terminadas. La próxima planificación debe revisar fechas a partir de dependencias y capacidad disponible.

## Riesgos transversales y control de cambios

- Cambios de alcance: registrar motivo, impacto, prioridad y aceptación en un Issue antes de modificar el diseño.
- Inconsistencia de datos: restringir cantidades y códigos, usar transacciones y documentar pruebas.
- Pérdida de evidencia: mantener los archivos en GitHub y comprobar cada versión por su commit.
- Retrasos por dependencias: revisar primero requisitos, UML, arquitectura y base de datos; después programar los módulos.

Flujo previsto: Issue con alcance y aceptación, rama de trabajo, cambio y documentación, revisión mediante pull request, integración a `main` y actualización del tablero. Si falla una verificación, el Issue permanece abierto.

La planificación de Semana VI está consolidada en esta página. Ver también [comunicación con interesados](comunicacion.md), a partir de Semana VII.
