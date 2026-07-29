# Teoría completa V3 profesional — Experimentación avanzada

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?**

Experimentos secuenciales, heterogeneidad y múltiples métricas requieren diseño previo. Mirar datos repetidamente altera error tipo I; segmentar después de observar crea descubrimientos frágiles. Guardrails y reglas de decisión deben fijarse junto con el plan de análisis.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Sequential testing; Cluster randomization; CUPED. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.

**Pregunta:** ¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Sequential testing

Mirar repetidamente con umbral fijo infla α. Alpha spending o pruebas secuenciales controlan error.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **unidad/interferencia**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **SRM**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Sequential testing** con **always-valid p-values**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Sequential testing**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Cluster randomization

La unidad asignada es grupo; la correlación intracluster reduce tamaño efectivo.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **MDE**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **ICC**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Cluster randomization** con **Bayesian experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Cluster randomization**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### CUPED

Reduce varianza con covariable pretratamiento; theta se estima sin usar información posterior.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **randomization**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **carryover**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **CUPED** con **bandits vs experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **CUPED**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### MDE

Efecto mínimo relevante conecta diseño con decisión. Simulación incorpora distribuciones reales.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **variance reduction**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **novelty**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **MDE** con **network experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **MDE**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Multiple variants

Comparar muchos brazos requiere control de multiplicidad y estrategia de selección.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **sequential plan**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **peeking**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Multiple variants** con **geo experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Multiple variants**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Heterogeneous effects

Subgrupos deben preespecificarse o validarse para evitar descubrimientos espurios.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **cluster SE**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **multiple arms**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Heterogeneous effects** con **always-valid p-values**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Heterogeneous effects**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Interference

Tratamiento de una unidad afecta otra; diseños por clusters o exposición parcial modelan la red.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **guardrails**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **subgroup multiplicity**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Interference** con **Bayesian experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Interference**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Switchback

Alterna tratamiento en bloques de tiempo para sistemas compartidos, cuidando carryover.

En el caso conductor —Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.— este concepto afecta directamente **decision**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **SRM**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Switchback** con **bandits vs experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Switchback**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Design effect aproximado por cluster de tamaño m e ICC ρ.

$$
DE=1+(m-1)\rho
$$

Design effect aproximado por cluster de tamaño m e ICC ρ. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Tamaño efectivo aproximado.

$$
n_{efectivo}=\frac{n}{DE}
$$

Tamaño efectivo aproximado. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se aplica CUPED, errores cluster por tienda, cuatro looks con límite conservador y simulación de potencia para distintos deltas.

El notebook utiliza statsmodels. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
