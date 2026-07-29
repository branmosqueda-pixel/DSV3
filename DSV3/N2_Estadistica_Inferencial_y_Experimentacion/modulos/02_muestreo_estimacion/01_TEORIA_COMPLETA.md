# Teoría completa V3 profesional — Muestreo, estimadores e intervalos

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?**

La precisión depende del diseño de muestreo, no solo del tamaño. Estratos, conglomerados y probabilidades desiguales alteran varianzas y pesos. Un intervalo responde al procedimiento de repetición bajo supuestos; no significa que exista una probabilidad posterior de 95% sobre un parámetro fijo.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Población objetivo; Diseño de muestreo; Estimador. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.

**Pregunta:** ¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Población objetivo

Es el conjunto sobre el que se pretende concluir. El marco muestral es la lista accesible; su diferencia crea sesgo de cobertura.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **definir población**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar composición muestra/población**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Población objetivo** con **Horvitz-Thompson**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Diseño de muestreo

Aleatorio simple, estratificado y por conglomerados producen distintas probabilidades de inclusión y varianzas.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **identificar marco**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **effective sample size**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Diseño de muestreo** con **finite population correction**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Estimador

Es una regla aplicada a la muestra. Sesgo, varianza y error cuadrático medio describen su comportamiento en repeticiones hipotéticas.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **elegir diseño**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **cluster robust SE**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Estimador** con **survey calibration**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Error estándar

Mide variabilidad del estimador, no dispersión de observaciones. Disminuye con n cuando las observaciones aportan información independiente.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **calcular pesos si aplica**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **bootstrap por unidad correcta**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Error estándar** con **bootstrap por clusters**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Intervalo de confianza

Procedimiento que, repetido, cubre el parámetro con cierta frecuencia. No significa probabilidad posterior del parámetro bajo interpretación frecuentista.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **estimar**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sensibilidad a pesos**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Intervalo de confianza** con **missing not at random**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Bootstrap

Re-muestrea la muestra para aproximar la distribución del estimador. Puede fallar con muestras pequeñas, dependencias o extremos no representados.

En el caso conductor —Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.— este concepto afecta directamente **cuantificar error**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar composición muestra/población**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Bootstrap** con **Horvitz-Thompson**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Para muestreo independiente simple.

$$
SE(\bar X)=\frac{s}{\sqrt{n}}
$$

Para muestreo independiente simple. Verifica unidades: la raíz devuelve la escala original cuando proviene de una suma de cuadrados. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

### Compromiso entre sesgo y varianza.

$$
MSE(\hat\theta)=\operatorname{Var}(\hat\theta)+\operatorname{Bias}(\hat\theta)^2
$$

Compromiso entre sesgo y varianza. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se compara muestra aleatoria con muestra estratificada por canal y se calcula un intervalo bootstrap de la media de venta. Luego se seleccionan tiendas completas para observar el efecto de conglomerados.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
