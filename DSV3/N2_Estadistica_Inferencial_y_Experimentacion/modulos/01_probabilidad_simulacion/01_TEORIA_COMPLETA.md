# Teoría completa V3 profesional — Probabilidad y simulación

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?**

La probabilidad formaliza incertidumbre antes de observar datos y la simulación permite aproximar distribuciones cuando el cálculo cerrado es difícil. Monte Carlo requiere controlar semilla, número de repeticiones y error de simulación; una estimación estable no corrige un modelo probabilístico mal especificado.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Espacio muestral; Probabilidad condicional; Independencia. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.

**Pregunta:** ¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Espacio muestral

Define resultados posibles y eventos. Una probabilidad no tiene sentido sin especificar el experimento y la población.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **definir mecanismo**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **semillas múltiples**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Espacio muestral** con **Markov**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Probabilidad condicional

P(A|B) cambia el universo a casos donde B ocurrió. Confundir P(A|B) con P(B|A) causa errores diagnósticos.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **elegir distribución**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **convergencia por repeticiones**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Probabilidad condicional** con **Monte Carlo variance reduction**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Independencia

Dos eventos son independientes si conocer uno no cambia la probabilidad del otro. No se deduce de correlación cercana a cero.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **fijar semilla**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **validar soporte**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Independencia** con **Bayes**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Variables aleatorias

Asignan números a resultados. Distribución, esperanza y varianza describen comportamiento repetido, no garantizan un resultado individual.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **simular**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar frecuencias con probabilidades**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Variables aleatorias** con **procesos de Poisson**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Monte Carlo

Aproxima cantidades repitiendo simulaciones bajo supuestos explícitos. El error de simulación disminuye aproximadamente con la raíz del número de repeticiones.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **comparar con resultado analítico**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **revisar independencia**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Monte Carlo** con **copulas**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Ley de los grandes números

La media muestral converge a la esperanza bajo condiciones; no afirma que una muestra finita será cercana ni que los datos sean independientes.

En el caso conductor —Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.— este concepto afecta directamente **hacer sensibilidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **semillas múltiples**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Ley de los grandes números** con **Markov**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Probabilidad condicional.

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
$$

Probabilidad condicional. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Teorema de Bayes.

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}
$$

Teorema de Bayes. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Variabilidad respecto a la esperanza.

$$
\operatorname{Var}(X)=E[(X-E[X])^2]
$$

Variabilidad respecto a la esperanza. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se simulan 20,000 periodos de 100 visitas con p=0.08. La distribución de conversiones muestra que observar 5 o 11 conversiones puede ser compatible con el mismo proceso.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
