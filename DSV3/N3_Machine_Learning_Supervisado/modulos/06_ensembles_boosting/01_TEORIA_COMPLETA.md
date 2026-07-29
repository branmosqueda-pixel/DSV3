# Teoría completa V3 profesional — Ensembles, XGBoost y LightGBM

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?**

Bagging reduce varianza mediante diversidad; boosting reduce error ajustando sucesivamente el gradiente de la pérdida. XGBoost y LightGBM implementan esa idea con aproximaciones, regularización y estructuras de árbol diferentes. La comparación profesional incluye estabilidad, calibración, latencia, tamaño y dependencia operativa.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Bagging; Random Forest; Boosting aditivo. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.

**Pregunta:** ¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Bagging

Entrena estimadores en muestras bootstrap y promedia. Reduce varianza cuando los árboles son inestables y sus errores no son perfectamente correlacionados.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **mismo split y features**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **curvas train-valid**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Bagging** con **DART**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Bagging**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Random Forest

Añade selección aleatoria de variables en cada split, decorrelacionando árboles. n_estimators reduce varianza de Monte Carlo; profundidad y hojas controlan complejidad individual.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **baseline lineal o forest simple**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **best_iteration**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Random Forest** con **monotonic constraints**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Random Forest**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Boosting aditivo

Construye una suma de aprendices débiles. Cada etapa aproxima el gradiente negativo de la pérdida respecto a predicciones actuales.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **presupuesto de iteraciones**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sensibilidad learning_rate/trees**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Boosting aditivo** con **class imbalance**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Boosting aditivo**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Shrinkage

learning_rate escala la contribución de cada árbol. Tasas pequeñas suelen requerir más árboles y pueden generalizar mejor a mayor costo.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **early stopping con validación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **overfit por hojas**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Shrinkage** con **GPU**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Shrinkage**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### XGBoost

Optimiza una aproximación de segundo orden con regularización, subsampling y manejo eficiente de sparsity. Sus hiperparámetros interactúan; no se interpretan aisladamente.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **métricas y recursos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **importancia inestable**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **XGBoost** con **histogram algorithms**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **XGBoost**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### LightGBM

Crece árboles leaf-wise y usa histogramas. Puede ser rápido, pero num_leaves y min_data_in_leaf deben limitar hojas demasiado específicas.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **semillas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **latencia batch vs online**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **LightGBM** con **calibration after boosting**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **LightGBM**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Early stopping

Monitorea una métrica en datos no usados para ajustar splits del árbol actual y conserva la mejor iteración. Usar test para detener consume el test.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **selección documentada**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **curvas train-valid**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Early stopping** con **DART**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Early stopping**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Benchmark sistémico

Desempeño, varianza entre semillas, latencia, memoria, tamaño y mantenibilidad forman la comparación real.

En el caso conductor —Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.— este concepto afecta directamente **mismo split y features**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **best_iteration**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Benchmark sistémico** con **monotonic constraints**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Benchmark sistémico**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Promedio de B árboles.

$$
\hat f_{bag}(x)=\frac{1}{B}\sum_{b=1}^{B}T_b(x)
$$

Promedio de B árboles. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Actualización de boosting.

$$
F_m(x)=F_{m-1}(x)+\eta h_m(x)
$$

Actualización de boosting. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Gradiente y Hessiano usados por XGBoost.

$$
g_i=\frac{\partial L(y_i,\hat y_i)}{\partial \hat y_i},\quad h_i=\frac{\partial^2 L}{\partial \hat y_i^2}
$$

Gradiente y Hessiano usados por XGBoost. Interpreta la derivada como sensibilidad local; su signo indica dirección, no tamaño causal. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Pérdida más regularización de árboles.

$$
Obj=\sum_i L(y_i,\hat y_i)+\sum_k\Omega(f_k)
$$

Pérdida más regularización de árboles. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Los tres modelos se entrenan con el mismo split. XGBoost y LightGBM usan eval_set y early stopping; se mide ROC/PR, segundos de entrenamiento, KB del artefacto y latencia de 1,000 filas. Después un bosque se repite con cinco semillas y varias profundidades.

El notebook utiliza RandomForestClassifier, XGBClassifier, LGBMClassifier. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
