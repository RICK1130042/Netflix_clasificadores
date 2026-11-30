# Design thinking · del diseño al producto

La [especificación inicial versionada](../contrato-prompt.md) propone tarjetas, filtros por plan y comparación de modelos. Se usa como evidencia del diseño en Git. Las capturas del equipo muestran la evolución, aunque no sustituyen el archivo original del mockup ni acreditan entrevistas de usuario.

| Etapa | Evidencia | Cambio que puede observarse |
|---|---|---|
| Empatizar y definir | [Contrato del prompt](../contrato-prompt.md) y [objetivo](../negocio.md) | Se documenta una persona que decide a qué segmentos dirigir retención y qué información necesita. |
| Idear y prototipar | [Propuesta de Ricardo](../Netflix_B2_Build_Test/ideas/A01666859.md) y [comparación del resumen](../Netflix_B2_Build_Test/evidencias/img/comparacion_resumen.png) | Las tarjetas del diseño inicial se convierten en una lectura ejecutiva seguida de evidencia. |
| Iterar | [Comparación de explorar](../Netflix_B2_Build_Test/evidencias/img/comparacion_explorar.png) y [ficha B3](entregable-3.md) | Se muestran el filtro y la cantidad visible para que el usuario sepa qué población está viendo. Se incorpora jerarquía, preguntas por gráfica y un estado vacío que detiene cálculos. |
| Probar | [Observaciones de octubre](observaciones-21-oct.md) y [corridas](evidencia-ci.md) | Se comprueba que el rol limita el acceso y que cambios de tipo o contraste se detectan. La prueba automatizada no sustituye la defensa con personas. |

La exposición final y el mockup original deben cotejarse con archivos del equipo si se aportan. Esta página cita la evidencia versionada disponible.


## Comparación del diseño original con el producto

El [contrato versionado el 9 de noviembre](https://github.com/RICK1130042/Netflix_clasificadores/blob/07a8e1ce5f9dd0de4584bf2ba475c58d893140d9/Contrato_del_prompt.md) conserva el diseño escrito asociado con el mockup. Sus secciones 5 y 6 documentan cambios y decisiones del equipo. Esta comparación usa ese texto y las capturas versionadas.

| Diseño documentado | Producto final | Motivo del cambio |
|---|---|---|
| Indicadores generales y comparación de modelos en el panorama inicial | Resumen ejecutivo con KPIs y página separada para comparación técnica | Gerencia puede revisar magnitud y prioridades. El analista puede profundizar en desempeño sin saturar el resumen. |
| Filtro por plan y exploración del comportamiento | Plan y clúster con corte activo y conteo; selección vacía con explicación y detención | Hace visible el denominador de cada lectura y evita interpretar una gráfica sin observaciones. |
| Vistas orientadas a distintos perfiles con una primera interfaz combinada | Menú de gerencia y de analista con controles de servidor | El equipo documentó problemas de navegación de la interfaz combinada. La separación actual también limita la exposición de registros individuales. |
| Fondo oscuro, tarjetas y gráficas rojas | Paleta centralizada, etiquetas con significado y contraste probado | Conserva la identidad visual con umbrales comprobables de legibilidad. |
| Propuesta individual de priorizar contactos por segmento | Panel de campañas con vista agregada y herramientas CRM para analista | La exploración se convierte en una decisión de a quién considerar primero. El tablero identifica los resultados de campaña como simulación. |

Capturas del equipo: [resumen](../Netflix_B2_Build_Test/evidencias/img/comparacion_resumen.png) y [exploración](../Netflix_B2_Build_Test/evidencias/img/comparacion_explorar.png). La imagen del mockup original sigue sin localizarse.
