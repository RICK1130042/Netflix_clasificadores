# Investigación 4 · Métricas del producto y del pipeline

## Producto

La [meta del Entregable 1](../negocio.md) propone detectar 70% de los abandonos revisando el 20% de la población elegible. La línea base descriptiva es 2,515/4,990 (50.4%) en el CSV activo y 2,515/5,000 (50.3%) en el original. La medición offline usa la partición histórica de prueba de 1,000 casos del modelo exportado, 20% de 5,000, estratificada con semilla 42. La fuente no acredita fechas de observación o un horizonte prospectivo.

Al ordenar por score se capturaron 200 abandonos entre los primeros 200 casos elegidos. En toda la prueba hubo 503 abandonos. La cobertura al 20% fue **200/503 = 39.76%** y la precisión en ese cupo **200/200 = 100%** en esta prueba histórica. El 70% no se alcanzó y es imposible en esta muestra con un cupo de 200, aun con ordenamiento perfecto: requeriría capturar al menos 353 casos. Como referencia teórica, un orden aleatorio captura en expectativa el 20% de los positivos con ese cupo. Hace falta acordar una meta factible y medirla en una cohorte independiente que represente a suscriptores activos. No se midió el impacto de una campaña real.

Reproducir con `python scripts/metricas_producto.py`. Véanse [métricas de clasificación y segmentación](04-metricas.md).

## Pipeline

Ventana observada: **25 de noviembre a las 00:00 a 30 de noviembre a las 10:12**, hora de Ciudad de México, con corte antes de publicar esta ficha. Contiene seis fechas calendario parciales; hubo menos historial ejecutable que la ventana ideal indicada en la consigna. Las métricas de despliegue corresponden al sitio de documentación de GitHub Pages, cuyo despliegue sí queda registrado por Actions. El servicio de Streamlit se verifica por URL y su historial operativo no se infiere a partir de Pages.

| Métrica | Resultado | Medición e interpretación |
|---|---|---|
| Frecuencia de despliegue | **4 publicaciones exitosas** en la ventana (dos el 26 y dos el 30) | Pushes de `main` con job de publicación exitoso. Es un conteo de entregas de documentación en una ventana corta. |
| Tiempo de entrega del cambio (aproximación) | **28 s de mediana** | De creación de la corrida por push a cierre del workflow de Pages. Tiempos de 24, 26, 30 y 41 s. Excluye el tiempo previo de desarrollo y revisión. |
| Proporción de despliegues fallidos registrados | **0/4 = 0%** | Ejecuciones de Pages en `main` de esa ventana. La muestra es corta y no acredita ausencia de incidentes de Streamlit. |
| Tiempo de recuperación | **65 s en el ensayo controlado** | Del inicio de la corrida de datos que rechazó el fixture sintético (17:56:51) al fin del job equivalente tras revertir (17:57:56), el 26. Recuperación de la señal de CI, no tiempo de recuperación de producción. Sin un incidente de Pages observado no se estima recuperación en producción. |

Corridas de Pages: [1](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45917717355), [2](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45918245801), [3](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/46456832333), [4](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/46458861943). Ensayo: [fallo](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45913862866/job/140228301485) y [job de recuperación](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45913928726/job/140228517554).
