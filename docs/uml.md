# Modelos UML

Las siguientes figuras se extrajeron de la Actividad IV, elaborada en Visual Paradigm Online. Conservan el diseño original y sus pendientes de revisión.

| Modelo | Evidencia técnica |
| --- | --- |
| Casos de uso | [Ver figura](evidencias/uml/casos-de-uso.png) |
| Clases | [Ver figura](evidencias/uml/clases.png) |
| Secuencia | [Ver figura](evidencias/uml/secuencia.png) |
| Comunicación | [Ver figura](evidencias/uml/comunicacion.png) |
| Actividades | [Ver figura](evidencias/uml/actividades.png) |

## Revisión técnica pendiente - #11

La revisión de la Semana VII identificó que la secuencia debe incorporar explícitamente la alternativa de stock insuficiente y revisar la línea de vida de Inventario, que aparece sin mensajes. También deben contrastarse los nombres de actores, entidades y módulos con la matriz de requisitos y la arquitectura.

El criterio de cierre será disponer de modelos corregidos, una exportación legible y correspondencia revisada con #5, #7 y #10. Las imágenes archivadas corresponden al diseño original y no se declaran corregidas por incorporarlas al repositorio.

## Enlaces originales de autoría

- [Casos de uso](https://online.visual-paradigm.com/share.jsp?id=343730363632302d32)
- [Clases](https://online.visual-paradigm.com/share.jsp?id=343730363632302d33)
- [Secuencia](https://online.visual-paradigm.com/share.jsp?id=343730363632302d34)
- [Comunicación](https://online.visual-paradigm.com/share.jsp?id=343730363632302d35)

Las figuras del repositorio permiten consultar la evidencia sin depender del acceso al editor.

## Observaciones adicionales de la revisión visual

- En clases, revisar los atributos `contraseña` y `rol` que aparecen en Venta, y `rol` en Proveedor: no corresponden a esas entidades según los requisitos actuales. Completar asociaciones y multiplicidades.
- En comunicación, diferenciar los objetos rotulados repetidamente como InterfazVentas para reflejar interfaz, negocio e inventario.
- En actividades, revisar la dirección de flechas, los caminos de decisión y sus condiciones para que el flujo sea inequívoco.

Estos hallazgos alimentan #11; la versión archivada se mantiene identificada como diseño pendiente de corrección.
