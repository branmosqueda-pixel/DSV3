# Teoría completa V3 profesional — Clustering y segmentación

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?**

Clustering impone una partición incluso cuando no existen grupos naturales. Escala, distancia, selección de variables y número de clusters definen la geometría. La utilidad se valida por estabilidad, interpretabilidad y acciones diferenciadas, no solo por silhouette.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Representación; K-Means; Inicialización. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.

**Pregunta:** ¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Representación

El clustering opera sobre features y distancia; cambiar escala o transformación cambia el significado de cercanía.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **unidad cliente**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **escala**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Representación** con **GMM**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### K-Means

Minimiza suma de distancias cuadradas a centroides. Favorece grupos aproximadamente esféricos y de varianza similar.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **features accionables**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **outliers**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **K-Means** con **HDBSCAN**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Inicialización

k-means++ y múltiples n_init reducen soluciones locales deficientes.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **transformación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **cluster size**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Inicialización** con **spectral**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Silhouette

Compara cohesión y separación; puede favorecer estructuras simples y no mide utilidad comercial.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **varios k**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **silhouette por punto**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Silhouette** con **mixed data**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Perfilado

Los clusters se interpretan con variables originales, tamaño, estabilidad y acciones posibles.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **estabilidad**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **stability ARI**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Perfilado** con **uplift by segment**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Estabilidad

Se compara asignación bajo semillas, muestras y periodos. Segmentos inestables no son buena base de política.

En el caso conductor —Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.— este concepto afecta directamente **perfilado**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **drift temporal**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Estabilidad** con **GMM**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Objetivo K-Means.

$$
\min_{C_1,\ldots,C_K}\sum_{k=1}^{K}\sum_{x_i\in C_k}\lVert x_i-\mu_k\rVert^2
$$

Objetivo K-Means. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Silhouette individual.

$$
s(i)=\frac{b(i)-a(i)}{\max(a(i),b(i))}
$$

Silhouette individual. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

RFM se transforma con log1p y StandardScaler. Se comparan k=2…8 y se perfilan medianas originales del k elegido.

El notebook utiliza KMeans. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
