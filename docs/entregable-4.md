[Documentación publicada](https://rick1130042.github.io/Netflix_clasificadores/)
[Corrida verde del cierre del 30 de noviembre](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/46463468057)

# Entregable 4 · Guía de evaluación acumulada

La evaluación se hace sobre el cierre del 30 de noviembre. Los cuatro entregables valen 25 puntos cada uno. Las notas de avances quedan como retroalimentación.

## 1. Métricas de producto

La línea base del CSV de entrega es **2,515/4,990 (50.4%)** de cancelaciones observadas. Para comprobar la meta de detectar el 70% con un cupo del 20%, el modelo histórico ordenó una prueba de 1,000 casos. En los primeros 200 se capturaron **200 de 503 abandonos (39.76%)**. Dada esa prevalencia, ni un ordenamiento perfecto llega al 70% con ese cupo. Esta es una medición retrospectiva; no acredita detección futura ni efecto de campaña. [Reproducción y límites](../investigacion/metricas.md) · [Métricas de clasificación y segmentación](../investigacion/04-metricas.md).

## 2. Métricas del pipeline

Del 25 de noviembre a las 00:00 al 30 de noviembre a las 10:12, hora de Ciudad de México, se observaron **4 publicaciones de Pages**, **28 s** de mediana de push a publicación y **0/4 ejecuciones fallidas**. En el ensayo aislado de tipos se midieron **65 s** desde el inicio de la corrida roja hasta el fin del job verde. Ese tiempo mide recuperación de la comprobación en CI. [Ventana, definiciones, límites y corridas](../investigacion/metricas.md).

## 3. Design thinking

Se compararon el contrato original versionado, las capturas del equipo y el producto final. Se separó el resumen ejecutivo del análisis técnico, se hizo visible el denominador de los filtros y se añadió separación por rol y validación de contraste. La [matriz de cambios y capturas](design-thinking.md) explica cada decisión. El archivo del mockup original no está disponible.

## 4. Uso de asistentes por etapa del SDLC

El [análisis por etapa](../prompts/analisis-sdlc.md) separa la asistencia de las decisiones humanas. El [registro B1 recuperado](../prompts/B1.md) proviene del contrato original. [B2](../prompts/B2.md), [B3](../prompts/B3.md) y [B4](../prompts/B4.md) distinguen extractos, verificaciones y datos que no constan.

## 5. Guía para calificar los cuatro entregables

### Entregable 1 · 25 puntos

| Criterio | Pts | Evidencia |
|---|---:|---|
| URL sin sesión y dataset asignado | 6 | [Dashboard público](https://rick1130042-netflix-clasificadores-app-rzfx7h.streamlit.app/) · [fuente y derivado](../datos/README.md). La vista pública muestra agregados del dataset sin credenciales; las vistas por rol se protegen por separado. |
| Observaciones del 21 de octubre | 6 | [Seguimiento](observaciones-21-oct.md) · [roles](../tests/test_roles.py) · [procedimiento del CSV](../contrato-datos.md). La asignación nominal del responsable sigue por confirmar. |
| Contrato del prompt | 5 | [Especificación, prompt literal y cambios](../contrato-prompt.md). |
| Objetivo de negocio | 4 | [Decisión, línea base y meta](../negocio.md) · [resultado medido](../investigacion/metricas.md). |
| Registro de prompts con etapas | 4 | [B1](../prompts/B1.md). Hay evidencia original recuperada y campos históricos que no constan. |

### Entregable 2 · 25 puntos

| Criterio | Pts | Evidencia |
|---|---:|---|
| Tres cambios al flujo y ubicación | 5 | [Investigación del ciclo](../Netflix_B2_Build_Test/investigacion/claude.md). |
| Resumen con tres preguntas | 2.5 | [Investigación B2](../Netflix_B2_Build_Test/investigacion/claude.md). |
| Tipos numéricos visibles en la app | 3.75 | En el tablero, abrir «Ver revisión de tipos del CSV» · [validación ejecutable](../validacion_datos.py) · [corrida de datos](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/46463468057). |
| Contrato de datos por columna | 3.75 | [Diccionario de 14 columnas y ausencias](../Netflix_B2_Build_Test/contrato-datos.md). |
| Pipeline bloquea un cambio inválido | 3 | [Job rojo deliberado](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45913862866/job/140228301485) · [reversión](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45913928726/job/140228517554). |
| Tabla con procedencia, orden e índice | 2 | [Implementación](../app.py) · [prueba de tabla](../tests/test_tabla.py). En «Explorar clientes», ver la tabla por segmento y la procedencia de cada columna. |
| Compromiso individual | 3 | [Avance de Ricardo](../Netflix_B2_Build_Test/evidencias/avance_A01666859.md). La evaluación individual corresponde al docente. |
| Propuesta individual | 2 | [Idea, usuario y decisión](../Netflix_B2_Build_Test/ideas/A01666859.md). |

### Entregable 3 · 25 puntos

| Criterio | Pts | Evidencia |
|---|---:|---|
| Pregunta de cada gráfica | 5 | [Fichas](../graficas.md) y textos visibles en el tablero. |
| Contraste WCAG con verde y rojo | 4 | [Prueba automatizada](../tests/test_contrast.py) · [verde](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/46463467938) · [rojo deliberado](https://github.com/RICK1130042/Netflix_clasificadores/actions/runs/45913949554). |
| Jerarquía aplicada y justificada | 4 | [Investigación 1 y decisión visual](../investigacion/01-jerarquia.md). |
| Paleta inclusiva | 3 | [Fichas y criterios no cromáticos](entregable-3.md) · [paleta](../estilos.py). |
| Selección vacía declarada y detenida | 3 | [Ficha de estados vacíos](entregable-3.md) · implementación en [app.py](../app.py). |
| Dos controles con contexto y conteo | 3 | [Ficha de controles](entregable-3.md) · filtros de plan y clúster en el tablero. |
| Autenticación por persona | 2 | [Matriz, mecanismo y límites](../acceso.md) · [prueba de ambos roles](../tests/test_roles.py). |
| B3 e investigación 3 | 1 | [Registro B3](../prompts/B3.md) · [investigación de acceso](../investigacion/03-acceso.md). La validación histórica del equipo no está acreditada por CI. |

### Entregable 4 · 25 puntos

| Criterio | Pts | Evidencia |
|---|---:|---|
| Producto y pipeline, número, ventana e implicación | 6 | [Investigación 4](../investigacion/metricas.md) y secciones 1–2. |
| Seis binarios juntos en la versión publicada | 5 | Corrida de la segunda línea (commit de la app `27087d2`) y URL pública. Comprobar en la misma versión el resumen sin sesión; revisión de tipos; tabla de segmentos; preguntas; contraste; y selección vacía. En Cloud se comprobó la vista pública con 4,990 filas, 50.4% de abandono y el control de tipos desplegable. La navegación y la tabla se probaron con ambos roles en local. La comprobación de las cuentas de demostración en Cloud queda para la evaluación. |
| Design thinking y evolución del mockup | 5 | [Comparación y capturas](design-thinking.md). |
| Documentación publicada por CI | 3 | [Sitio](https://rick1130042.github.io/Netflix_clasificadores/) · [workflow de publicación](https://github.com/RICK1130042/Netflix_clasificadores/actions/workflows/documentacion.yml). |
| Prompts por etapa | 3 | [Análisis de delegación y decisiones humanas](../prompts/analisis-sdlc.md). |
| Presentación y defensa | 3 | Presentación final en Canvas y defensa individual del 2 de diciembre. |

**Artefacto 15.** El [historial original de main](https://github.com/RICK1130042/Netflix_clasificadores/commits/main/) sigue disponible; consulte también [contribuyentes](https://github.com/RICK1130042/Netflix_clasificadores/graphs/contributors). Los archivos con aportaciones documentan trabajo, pero los commits propios de cada integrante se verifican en GitHub. No atribuir commits por inferencia.

## 6. Documentación viva

[Sitio generado y publicado por GitHub Actions](https://rick1130042.github.io/Netflix_clasificadores/) · [Checklist complementario de 15 artefactos](entrega-final.md).
