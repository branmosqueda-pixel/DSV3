# Teoría completa V3 profesional — Sistemas de recomendación

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?**

Un recomendador decide qué mostrar bajo exposición selectiva. Similaridad, factorización y ranking aprenden de interacciones observadas, pero los no clics no son negativos aleatorios. Evaluación offline requiere cortes temporales y candidatos realistas; diversidad, novedad y cobertura complementan precisión.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Feedback implícito; Popularidad; Similitud item-item. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Se generan recomendaciones de vinos a partir de historial implícito de compra.

**Pregunta:** ¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Feedback implícito

Una compra indica interacción, no preferencia negativa de los no comprados.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **evento y tiempo**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **leakage temporal**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Feedback implícito** con **matrix factorization**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Feedback implícito**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Popularidad

Baseline fuerte y estable; puede concentrar exposición y perjudicar catálogo largo.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **baseline popularidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **popularity bias**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Popularidad** con **two-tower**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Popularidad**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Similitud item-item

Productos con patrones de usuarios similares se recomiendan entre sí. Coseno ignora magnitud absoluta.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **candidate generation**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **coverage**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Similitud item-item** con **bandits**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Similitud item-item**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Matriz dispersa

La mayoría de pares usuario-producto no tienen interacción; la ausencia es ambigua.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **ranking**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **new users**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Matriz dispersa** con **session-based**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Matriz dispersa**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Evaluación temporal

Se oculta una interacción futura y se recomienda con pasado para evitar leakage.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **offline temporal**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **feedback loops**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Evaluación temporal** con **counterfactual evaluation**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Evaluación temporal**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Ranking metrics

Precision@k, recall@k, MAP y NDCG evalúan orden; cobertura y diversidad miden efectos sistémicos.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **diversidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **inventory constraints**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Ranking metrics** con **matrix factorization**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Ranking metrics**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Cold start

Usuarios/productos nuevos requieren contenido, popularidad contextual o exploración.

En el caso conductor —Se generan recomendaciones de vinos a partir de historial implícito de compra.— este concepto afecta directamente **experimento online**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **leakage temporal**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Cold start** con **two-tower**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Cold start**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Similitud coseno.

$$
cos(a,b)=\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}
$$

Similitud coseno. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Relevantes entre k recomendaciones.

$$
Precision@k=\frac{|R_k\cap G|}{k}
$$

Relevantes entre k recomendaciones. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se crea matriz cliente-producto, similitud coseno y recomendaciones item-item. Leave-one-out calcula hit-rate@10 y se reporta cobertura.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
