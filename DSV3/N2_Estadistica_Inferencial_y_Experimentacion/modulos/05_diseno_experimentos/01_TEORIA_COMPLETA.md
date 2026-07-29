# Teoría completa V3 profesional — Diseño y análisis de experimentos

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?**

La aleatorización busca intercambiabilidad entre grupos. El análisis debe seguir la unidad de asignación, anticipar potencia, definir métrica primaria y evitar detenerse al observar significancia. CUPED reduce varianza usando información previa sin contaminar el periodo de tratamiento.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Unidad de aleatorización; Unidad de análisis; SUTVA e interferencia. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.

**Pregunta:** ¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Unidad de aleatorización

Entidad asignada al tratamiento. Debe coincidir con la independencia del análisis o requerir errores por clusters.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **hipótesis y MDE**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **balance previo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Unidad de aleatorización** con **cluster experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Unidad de aleatorización**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Unidad de análisis

Entidad de la métrica. Puede diferir de aleatorización, lo que exige agregación o modelos jerárquicos.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **unidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sample ratio mismatch**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Unidad de análisis** con **switchback**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Unidad de análisis**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### SUTVA e interferencia

El resultado de una unidad no debería depender del tratamiento de otras bajo el diseño simple. Promociones entre clientes pueden violarlo.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **asignación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **exposición**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **SUTVA e interferencia** con **factorial**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **SUTVA e interferencia**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Potencia y MDE

El diseño debe especificar el menor efecto relevante y probabilidad de detectarlo, no elegir n por conveniencia.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **instrumentación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **attrition**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Potencia y MDE** con **sequential designs**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Potencia y MDE**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Intention-to-treat

Compara según asignación y preserva aleatorización; per-protocol puede reintroducir selección.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **plan de análisis**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **interferencia**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Intention-to-treat** con **heterogeneous effects**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Intention-to-treat**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### CUPED

Usa una covariable pretratamiento correlacionada con la métrica para reducir varianza sin cambiar el estimando bajo condiciones.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **QA de balance**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **peeking**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **CUPED** con **cluster experiments**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **CUPED**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Guardrails

Métricas que impiden optimizar la principal a costa de daño, como quejas o cancelaciones.

En el caso conductor —Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.— este concepto afecta directamente **estimación ITT**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **balance previo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Guardrails** con **switchback**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Guardrails**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Diferencia de medias bajo asignación válida.

$$
\hat\tau=\bar Y_T-\bar Y_C
$$

Diferencia de medias bajo asignación válida. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Ajuste CUPED con covariable previa.

$$
Y_{cuped}=Y-\theta(X-\bar X)
$$

Ajuste CUPED con covariable previa. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se prueba diferencia de conversión, se calcula tamaño por brazo para un aumento de 2 puntos y se mide reducción de varianza al ajustar revenue con gasto previo.

El notebook utiliza statsmodels. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
