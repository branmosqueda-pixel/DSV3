# Teoría completa V3 profesional — Matemáticas esenciales para Data Science

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Qué significan geométricamente los modelos y cómo se optimizan?**

Álgebra lineal, cálculo y optimización no son adornos: explican por qué un modelo tiene solución, cuándo es inestable y cómo aprende. El número de condición anticipa sensibilidad; el gradiente señala una dirección local; la regularización cambia la geometría del problema y el compromiso sesgo-varianza.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Vectores; Matrices; Derivada y gradiente. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.

**Pregunta:** ¿Qué significan geométricamente los modelos y cómo se optimizan?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Vectores

Un vector puede representar una observación, coeficientes o una dirección. Norma y producto punto cuantifican magnitud y alineación.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **representar datos como arreglos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **shape mismatch**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Vectores** con **autovalores**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Vectores**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Matrices

Una matriz organiza observaciones y variables. Multiplicar Xβ combina cada fila con los coeficientes para producir predicciones.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **comprobar dimensiones**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **gradiente numérico frente a analítico**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Matrices** con **SVD**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Matrices**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Derivada y gradiente

La derivada mide cambio local; el gradiente reúne derivadas parciales y apunta hacia el incremento más rápido.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **derivar pérdida**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **curva de pérdida**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Derivada y gradiente** con **convexidad**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Derivada y gradiente**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Optimización

Minimizar una pérdida implica buscar parámetros. La tasa de aprendizaje controla el tamaño del paso; demasiado grande diverge y demasiado pequeña avanza lentamente.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **implementar gradiente**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **número de condición**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Optimización** con **regularización L1/L2**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Optimización**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Condicionamiento

Variables colineales hacen inestable la inversión y amplifican errores numéricos. Regularización y escalamiento pueden estabilizar.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **comparar con solución cerrada**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **efecto de escalamiento**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Condicionamiento** con **optimización estocástica**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Condicionamiento**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Probabilidad como medida

Variables aleatorias y esperanza conectan observaciones con incertidumbre; no son solo fórmulas de conteo.

En el caso conductor —Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.— este concepto afecta directamente **analizar sensibilidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **shape mismatch**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Probabilidad como medida** con **autovalores**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Probabilidad como medida**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Predicción lineal matricial.

$$
\hat{y}=X\beta
$$

Predicción lineal matricial. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Error cuadrático medio como norma.

$$
J(\beta)=\frac{1}{n}\lVert X\beta-y\rVert_2^2
$$

Error cuadrático medio como norma. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Gradiente usado por descenso.

$$
\nabla J(\beta)=\frac{2}{n}X^T(X\beta-y)
$$

Gradiente usado por descenso. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Actualización iterativa con tasa η.

$$
\beta_{t+1}=\beta_t-\eta\nabla J(\beta_t)
$$

Actualización iterativa con tasa η. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Con cuatro puntos se calcula β mediante ecuaciones normales y por descenso de gradiente. Las soluciones deben aproximarse; después se examina el número de condición para discutir estabilidad.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
