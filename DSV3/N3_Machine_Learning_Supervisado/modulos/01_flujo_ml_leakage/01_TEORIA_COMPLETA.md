# Teoría completa V3 profesional — Flujo de Machine Learning y prevención de leakage

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?**

Leakage ocurre cuando el entrenamiento utiliza información no disponible en el momento de decisión o cruza fronteras de validación. El pipeline correcto fija una fecha de corte, separa entidades o periodos y aprende transformaciones dentro de cada fold. Un AUC extraordinario es motivo de auditoría, no de celebración automática.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Target y horizonte; Ventana de observación; Leakage de target. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.

**Pregunta:** ¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Target y horizonte

El resultado debe definirse con ventana y fecha de corte. “Default” sin horizonte no especifica cuándo se conoce.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **definir prediction time**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **feature availability table**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Target y horizonte** con **point-in-time joins**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Ventana de observación

Periodo permitido para construir features. Debe terminar antes del momento de predicción.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **inventario de features**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **permutation de fechas**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Ventana de observación** con **feature stores**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Leakage de target

Una variable contiene directa o indirectamente el resultado, como estado de cobranza posterior.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **lista de variables prohibidas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **drop strongest feature**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Leakage de target** con **label delay**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Leakage de partición

Preprocesar con todos los datos filtra información de validación a entrenamiento.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **split**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **group split**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Leakage de partición** con **backfills**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Split compatible

Aleatorio sirve si las unidades son intercambiables; tiempo, grupos o entidades repetidas requieren estrategias específicas.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **pipeline**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **auditar transformaciones**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Split compatible** con **training-serving skew**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Baseline

Dummy o regla simple revela si el modelo aporta sobre prevalencia y evita celebrar una métrica aislada.

En el caso conductor —Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.— este concepto afecta directamente **baseline**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **feature availability table**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Baseline** con **point-in-time joins**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Ejemplo trabajado que conecta teoría y código

Se entrena un pipeline sin variable futura y otro solo con collection_status_after_90d. El segundo parece superior, pero es imposible de usar al momento de decisión.

El notebook utiliza LogisticRegression, Pipeline, ColumnTransformer. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
