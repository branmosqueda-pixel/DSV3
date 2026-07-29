# Teoría completa V3 profesional — PCA y detección de anomalías

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo resumir variación multivariable y priorizar observaciones inusuales?**

PCA busca direcciones de máxima varianza lineal; una anomalía es una observación rara bajo una representación y un algoritmo. Varianza alta no equivale a relevancia de negocio y un contamination fijo impone cuántas alertas habrá. Las anomalías requieren revisión contra eventos y costos.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Covarianza; Componentes principales; Varianza explicada. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.

**Pregunta:** ¿Cómo resumir variación multivariable y priorizar observaciones inusuales?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Covarianza

Describe variación conjunta y depende de escala. Estandarizar convierte PCA en análisis de correlación aproximado.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **calidad temporal**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **loadings**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Covarianza** con **robust PCA**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Componentes principales

Direcciones ortogonales que maximizan varianza sucesiva. Son combinaciones lineales, no variables observadas.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **escala**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **scree plot**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Componentes principales** con **autoencoders**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Varianza explicada

Cuantifica proporción de variación, no información para una tarea ni importancia causal.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **PCA**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **reconstruction error**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Varianza explicada** con **change point detection**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Reconstrucción

Proyectar y reconstruir permite medir qué tan lejos está una observación del subespacio.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **selección k**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **contamination sensitivity**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Reconstrucción** con **multivariate control charts**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Isolation Forest

Aísla puntos mediante particiones aleatorias; anomalías requieren menos cortes en promedio.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **anomaly score**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **false alerts by machine**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Isolation Forest** con **online anomaly detection**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Validación de anomalías

Sin etiquetas, se usan revisión experta, estabilidad, eventos posteriores y costo de inspección.

En el caso conductor —Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.— este concepto afecta directamente **validación externa**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **loadings**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Validación de anomalías** con **robust PCA**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Proyección en k eigenvectores.

$$
Z=XW_k
$$

Proyección en k eigenvectores. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Error de reconstrucción.

$$
\text{error}_i=\lVert x_i-\hat x_i\rVert^2
$$

Error de reconstrucción. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se estandarizan tres sensores, se ajusta PCA y luego IsolationForest. La tasa de fallas posteriores se compara entre anomalías y normales.

El notebook utiliza PCA, IsolationForest. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
