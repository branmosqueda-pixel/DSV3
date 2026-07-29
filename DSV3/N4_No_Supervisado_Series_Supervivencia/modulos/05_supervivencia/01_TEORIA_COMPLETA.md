# Teoría completa V3 profesional — Análisis de supervivencia y modelos Cox

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?**

Los datos censurados contienen información parcial: sabemos que el evento no ocurrió hasta cierto tiempo. Kaplan–Meier estima supervivencia sin covariables, log-rank compara curvas bajo supuestos y Cox modela hazard relativo. Riesgo acumulado a un horizonte se obtiene de 1-S(t), no del hazard instantáneo.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Duración; Censura derecha; Función de supervivencia. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.

**Pregunta:** ¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Duración

Tiempo desde un origen definido hasta evento o cierre. Orígenes inconsistentes hacen incomparables las filas.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **origen y evento**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **curvas y at-risk table**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Duración** con **time-varying covariates**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Duración**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Censura derecha

Se conoce que T excede el tiempo observado, no el tiempo exacto. Debe ser no informativa condicionalmente para estimadores estándar.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **censura**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **censura por grupo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Censura derecha** con **competing risks**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Censura derecha**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Función de supervivencia

S(t)=P(T>t), probabilidad de permanecer sin evento más allá de t.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **KM**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **Schoenfeld**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Función de supervivencia** con **AFT**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Función de supervivencia**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Hazard

Tasa instantánea condicional a haber sobrevivido hasta t. No es una probabilidad acumulada y puede superar 1 en unidades de tasa.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **comparación de grupos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **concordance**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Hazard** con **left truncation**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Hazard**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Kaplan–Meier

Producto de probabilidades condicionales en tiempos de evento, incorporando censura en el conjunto en riesgo.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **Cox**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **residuales martingala**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Kaplan–Meier** con **recurrent events**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Kaplan–Meier**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Log-rank

Compara curvas ponderando diferencias entre eventos observados y esperados. Tiene mayor sensibilidad bajo riesgos proporcionales.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **HR e intervalos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **calibración temporal**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Log-rank** con **time-varying covariates**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Log-rank**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Cox PH

Modela hazard como baseline no paramétrico multiplicado por exp(Xβ). El hazard ratio es multiplicativo y constante en tiempo bajo PH.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **PH**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **curvas y at-risk table**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Cox PH** con **competing risks**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Cox PH**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Proporcionalidad

Se evalúa con residuos de Schoenfeld, gráficos e interacciones con tiempo. Una violación puede requerir estratificación o coeficientes temporales.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **perfiles y política**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **censura por grupo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Proporcionalidad** con **AFT**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Proporcionalidad**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

### Predicción temporal

El Cox produce supervivencia individual combinando baseline y riesgo relativo; se reportan probabilidades a horizontes útiles.

En el caso conductor —Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.— este concepto afecta directamente **origen y evento**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **Schoenfeld**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Predicción temporal** con **left truncation**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

Construye tres pruebas mentales: un caso pequeño cuyo resultado puedas calcular, un caso frontera y un caso adversarial que viole una precondición. Para **Predicción temporal**, explica de antemano qué patrón esperas en la salida y cómo distinguirías una limitación teórica de un bug de código.

## Formulación matemática y lectura crítica

### Kaplan–Meier.

$$
\hat S(t)=\prod_{t_i\le t}\left(1-\frac{d_i}{n_i}\right)
$$

Kaplan–Meier. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Modelo Cox.

$$
h(t\mid x)=h_0(t)\exp(x^T\beta)
$$

Modelo Cox. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Hazard ratio por unidad de covariable.

$$
HR_j=\exp(\beta_j)
$$

Hazard ratio por unidad de covariable. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Supervivencia individual bajo Cox.

$$
S(t\mid x)=S_0(t)^{\exp(x^T\beta)}
$$

Supervivencia individual bajo Cox. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se valida duración/evento, se estima KM general y por contrato, se ejecuta log-rank, se ajusta Cox con dummies y se exportan HR con intervalos. check_assumptions examina PH y dos perfiles reciben S(3), S(6) y S(12).

El notebook utiliza KaplanMeierFitter, CoxPHFitter. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
