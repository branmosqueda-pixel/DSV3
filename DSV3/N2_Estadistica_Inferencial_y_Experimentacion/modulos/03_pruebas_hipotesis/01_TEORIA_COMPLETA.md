# Teoría completa V3 profesional — Pruebas de hipótesis y tamaño de efecto

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?**

Una prueba cuantifica incompatibilidad con una hipótesis nula bajo un modelo. No mide importancia, probabilidad de que la hipótesis sea verdadera ni replicabilidad. Welch, métodos no paramétricos, tamaño de efecto, intervalos y corrección por multiplicidad responden preguntas distintas y deben leerse juntos.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Hipótesis nula; p-valor; Errores I y II. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.

**Pregunta:** ¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Hipótesis nula

Es un modelo de referencia sobre el parámetro o distribución, no una afirmación que se acepta como verdadera.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **definir estimando**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **gráficos de distribución**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Hipótesis nula** con **permutation tests**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Hipótesis nula**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### p-valor

Probabilidad, bajo H0 y supuestos, de un estadístico tan extremo o más. No es la probabilidad de que H0 sea cierta.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **fijar α antes**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **outliers**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **p-valor** con **equivalence tests**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **p-valor**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Errores I y II

α controla falsos positivos bajo el diseño; β depende del efecto, variabilidad y tamaño. Potencia es 1-β.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **inspeccionar supuestos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **dependencia por usuario**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Errores I y II** con **Bayesian testing**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Errores I y II**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Welch

Compara medias sin asumir varianzas iguales; sigue requiriendo independencia y una aproximación adecuada para la media.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **calcular efecto e intervalo**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **prueba de sensibilidad**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Welch** con **false sign rate**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Welch**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Pruebas no paramétricas

Mann–Whitney compara distribuciones/rangos; no siempre es una prueba pura de medianas.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **hacer prueba robusta**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **intervalos**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Pruebas no paramétricas** con **selective inference**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Pruebas no paramétricas**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Tamaño de efecto

Expresa magnitud en unidades originales o estandarizadas. Una diferencia estadísticamente detectable puede ser irrelevante.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **ajustar multiplicidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **subgrupos preespecificados**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Tamaño de efecto** con **permutation tests**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Tamaño de efecto**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Múltiples pruebas

Buscar muchos segmentos aumenta falsos descubrimientos. FWER y FDR responden a objetivos diferentes.

En el caso conductor —Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.— este concepto afecta directamente **decidir con costo**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **gráficos de distribución**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Múltiples pruebas** con **equivalence tests**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Múltiples pruebas**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Estadístico de Welch.

$$
t=\frac{\bar X_1-\bar X_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}
$$

Estadístico de Welch. Verifica unidades: la raíz devuelve la escala original cuando proviene de una suma de cuadrados. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Cohen d, sensible a la escala y distribución.

$$
d=\frac{\bar X_2-\bar X_1}{s_p}
$$

Cohen d, sensible a la escala y distribución. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se ejecutan Welch y Mann–Whitney para revenue, se calcula Cohen d y se repiten pruebas por tienda con ajuste Benjamini–Hochberg.

El notebook utiliza statsmodels. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
