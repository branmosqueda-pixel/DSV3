# Teoría completa V3 profesional — Análisis exploratorio y visualización

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Qué estructura, anomalías y segmentos existen antes de modelar?**

EDA es un proceso de generación y refutación de hipótesis sobre calidad, distribución y mecanismo. Una gráfica debe responder una pregunta, mostrar denominadores y evitar agregaciones que oculten heterogeneidad. Un valor extremo puede ser error, evento real o señal del fenómeno; el gráfico no decide por sí solo.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Distribución; Segmentación; Temporalidad. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.

**Pregunta:** ¿Qué estructura, anomalías y segmentos existen antes de modelar?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Distribución

Centro, dispersión, forma y colas describen una variable. Media y desviación son insuficientes ante asimetría o outliers.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **pregunta y unidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **ejes truncados**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Distribución** con **ECDF**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Segmentación

Un promedio global puede invertir o esconder patrones de grupos. Las comparaciones deben respetar tamaños y composición.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **perfil univariado**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **agregaciones inconsistentes**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Segmentación** con **visualización de incertidumbre**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Temporalidad

Las observaciones ordenadas en tiempo pueden tener tendencia, estacionalidad y autocorrelación; tratarlas como intercambiables distorsiona conclusiones.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **relaciones**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **categorías con pocos casos**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Temporalidad** con **small multiples**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Valores extremos

Un outlier es una observación inusual respecto a una regla, no necesariamente un error. Se investiga antes de eliminar.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **segmentos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **missingness por segmento**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Valores extremos** con **Simpson**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Gramática visual

Tipo de marca, eje, escala y orden deben corresponder a la pregunta. Una visualización comunica una comparación, distribución, relación o composición.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **tiempo**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar media y mediana**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Gramática visual** con **diseño accesible**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### EDA y confirmación

Explorar genera hipótesis. Las pruebas confirmatorias posteriores deben considerar que las hipótesis fueron sugeridas por los mismos datos.

En el caso conductor —Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.— este concepto afecta directamente **anomalías**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **ejes truncados**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **EDA y confirmación** con **ECDF**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Dispersión robusta.

$$
IQR=Q_{0.75}-Q_{0.25}
$$

Dispersión robusta. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Regla descriptiva para banderas; no criterio automático de borrado.

$$
[Q_1-1.5IQR,\ Q_3+1.5IQR]
$$

Regla descriptiva para banderas; no criterio automático de borrado. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se construye un resumen con percentiles 1 y 99, una serie diaria y una tabla por canal. Los extremos se separan para inspección y se evita declarar fraude o error sin evidencia.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
