# Teoría completa V3 profesional — Preprocesamiento y feature engineering

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?**

Las transformaciones son parámetros aprendidos y deben vivir dentro del pipeline. Imputar, escalar o codificar antes del split filtra información. Las features temporales requieren joins point-in-time y una definición explícita de disponibilidad; una columna correcta históricamente puede ser imposible en producción.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Pipeline; Imputación; Escalamiento. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.

**Pregunta:** ¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Pipeline

Encadena fit y transform para que los parámetros se aprendan dentro de cada fold.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **clasificar columnas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **nulos después de transform**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Pipeline** con **target encoding out-of-fold**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Imputación

Rellenar nulos crea supuestos. La mediana es robusta, pero puede ocultar missingness informativo; a veces se añade indicador.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **contratos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **dimensión**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Imputación** con **feature hashing**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Escalamiento

Afecta métodos basados en distancia o penalización; no suele ser necesario para árboles.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **pipeline**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **categorías desconocidas**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Escalamiento** con **splines**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Codificación

One-hot evita orden artificial. handle_unknown impide fallas con categorías nuevas, pero estas deben monitorearse.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **fit solo train**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **drift de escala**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Codificación** con **interaction constraints**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Cardinalidad

Categorías numerosas elevan dimensionalidad y riesgo de memorizar. Agrupación o encoding con validación puede ser preferible.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **unknown categories**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **feature availability**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Cardinalidad** con **feature stores**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Features temporales

Deben calcularse point-in-time; agregados que incluyen futuro son leakage aunque parezcan legítimos.

En el caso conductor —Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.— este concepto afecta directamente **feature names**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **nulos después de transform**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Features temporales** con **target encoding out-of-fold**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Escalamiento usando solo parámetros de entrenamiento.

$$
z=\frac{x-\mu_{train}}{\sigma_{train}}
$$

Escalamiento usando solo parámetros de entrenamiento. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

ColumnTransformer aplica imputación+escala a numéricas y one-hot a categóricas dentro de cross-validation. Se verifica que el número de nombres coincida con coeficientes.

El notebook utiliza LogisticRegression, Pipeline, ColumnTransformer. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
