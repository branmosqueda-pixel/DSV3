# Teoría completa V3 profesional — Deep Learning responsable

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?**

Responsabilidad técnica combina desempeño, calibración, robustez, equidad, privacidad y seguridad. Una métrica agregada puede ocultar daño en subgrupos. Las pruebas de perturbación y segmentación son diagnósticos, no certificados universales; la política debe incluir límites y escalamiento humano.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Intended use; Subgroup performance; Fairness criteria. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.

**Pregunta:** ¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Intended use

Especifica población, decisión y supervisión. Un modelo validado para priorizar no está validado para rechazo automático.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **impact assessment**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **small n**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Intended use** con **differential privacy**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Intended use**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Subgroup performance

Métricas agregadas pueden ocultar TPR/FPR distintos. Intervalos importan con grupos pequeños.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **grupos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **proxy features**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Subgroup performance** con **adversarial robustness**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Subgroup performance**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Fairness criteria

Demographic parity, equalized odds y calibration pueden ser incompatibles según prevalencias.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **métricas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **calibration by group**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Fairness criteria** con **model unlearning**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Fairness criteria**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Robustez

Mide sensibilidad a ruido, shift y entradas adversarias plausibles.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **robustez**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **OOD**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Robustez** con **red teaming**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Robustez**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Explicabilidad

Saliency o atribuciones pueden ser inestables; se usan para auditoría, no como garantía.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **documentación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **counterfactual tests**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Explicabilidad** con **algorithmic impact assessments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Explicabilidad**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Privacy

Datos y modelos pueden memorizar información; minimización, acceso y pruebas de fuga son controles.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **guardrails**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **appeals**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Privacy** con **differential privacy**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Privacy**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Human oversight

La revisión humana necesita autoridad, información y registro; no basta con añadir un botón.

En el caso conductor —Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.— este concepto afecta directamente **monitoring**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **small n**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Human oversight** con **adversarial robustness**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Human oversight**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Recall por grupo.

$$
TPR_g=P(\hat Y=1\mid Y=1,G=g)
$$

Recall por grupo. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Falsos positivos por grupo.

$$
FPR_g=P(\hat Y=1\mid Y=0,G=g)
$$

Falsos positivos por grupo. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se calcula AUC, TPR y FPR por región, Brier global y cambio de probabilidad ante ruido numérico.

El notebook utiliza RandomForestClassifier. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
