# Tratado técnico V3 — Ensembles, XGBoost y LightGBM

## Mecanismo profundo

Bagging reduce varianza mediante diversidad; boosting reduce error ajustando sucesivamente el gradiente de la pérdida. XGBoost y LightGBM implementan esa idea con aproximaciones, regularización y estructuras de árbol diferentes. La comparación profesional incluye estabilidad, calibración, latencia, tamaño y dependencia operativa.

## Supuestos y estructura del problema

### Bagging

Entrena estimadores en muestras bootstrap y promedia. Reduce varianza cuando los árboles son inestables y sus errores no son perfectamente correlacionados.

**Supuesto operativo.** La información que alimenta Bagging debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa curvas train-valid. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Random Forest

Añade selección aleatoria de variables en cada split, decorrelacionando árboles. n_estimators reduce varianza de Monte Carlo; profundidad y hojas controlan complejidad individual.

**Supuesto operativo.** La información que alimenta Random Forest debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa best_iteration. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Boosting aditivo

Construye una suma de aprendices débiles. Cada etapa aproxima el gradiente negativo de la pérdida respecto a predicciones actuales.

**Supuesto operativo.** La información que alimenta Boosting aditivo debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa sensibilidad learning_rate/trees. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Shrinkage

learning_rate escala la contribución de cada árbol. Tasas pequeñas suelen requerir más árboles y pueden generalizar mejor a mayor costo.

**Supuesto operativo.** La información que alimenta Shrinkage debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa overfit por hojas. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### XGBoost

Optimiza una aproximación de segundo orden con regularización, subsampling y manejo eficiente de sparsity. Sus hiperparámetros interactúan; no se interpretan aisladamente.

**Supuesto operativo.** La información que alimenta XGBoost debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa importancia inestable. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### LightGBM

Crece árboles leaf-wise y usa histogramas. Puede ser rápido, pero num_leaves y min_data_in_leaf deben limitar hojas demasiado específicas.

**Supuesto operativo.** La información que alimenta LightGBM debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa latencia batch vs online. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Early stopping

Monitorea una métrica en datos no usados para ajustar splits del árbol actual y conserva la mejor iteración. Usar test para detener consume el test.

**Supuesto operativo.** La información que alimenta Early stopping debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa curvas train-valid. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Benchmark sistémico

Desempeño, varianza entre semillas, latencia, memoria, tamaño y mantenibilidad forman la comparación real.

**Supuesto operativo.** La información que alimenta Benchmark sistémico debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa best_iteration. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Promedio de B árboles.

$$
\hat f_{bag}(x)=\frac{1}{B}\sum_{b=1}^{B}T_b(x)
$$

Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Actualización de boosting.

$$
F_m(x)=F_{m-1}(x)+\eta h_m(x)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Gradiente y Hessiano usados por XGBoost.

$$
g_i=\frac{\partial L(y_i,\hat y_i)}{\partial \hat y_i},\quad h_i=\frac{\partial^2 L}{\partial \hat y_i^2}
$$

Interpreta la derivada como sensibilidad local; su signo indica dirección, no tamaño causal. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Pérdida más regularización de árboles.

$$
Obj=\sum_i L(y_i,\hat y_i)+\sum_k\Omega(f_k)
$$

Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Supón que un nodo de XGBoost contiene gradientes cuya suma es $G=-12$ y Hessianos con suma $H=20$, con $\lambda=4$. El peso óptimo aproximado es $w^*=-G/(H+\lambda)=12/24=0.5$. Si aumentas $\lambda$ a 20, el peso baja a 0.3: la regularización contrae la contribución de la hoja. Este cálculo muestra por qué `reg_lambda` no es solo un parámetro abstracto. Después compara dos modelos: AUC 0.812 con 6 ms por 1,000 filas y AUC 0.815 con 24 ms. La diferencia técnica debe traducirse a volumen, SLA y costo antes de elegir.

## Alternativas y trade-offs

- **DART:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **monotonic constraints:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **class imbalance:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **GPU:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **histogram algorithms:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **calibration after boosting:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### curvas train-valid
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### best_iteration
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### sensibilidad learning_rate/trees
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### overfit por hojas
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### importancia inestable
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### latencia batch vs online
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Derivación de gradient boosting

Gradient boosting puede entenderse como optimización en el espacio de funciones. Partimos de una predicción constante $F_0(x)$ que minimiza la pérdida. Para pérdida logística binaria, esa constante está relacionada con el logit de la prevalencia. En la iteración $m$, calculamos para cada observación el pseudo-residuo

$$
r_{im}=-\left.\frac{\partial L(y_i,F(x_i))}{\partial F(x_i)}\right|_{F=F_{m-1}}.
$$

Después ajustamos un árbol $h_m(x)$ para aproximar esos pseudo-residuos. El nuevo ensamble es

$$
F_m(x)=F_{m-1}(x)+\eta\gamma_m h_m(x),
$$

donde $\eta$ es learning rate y $\gamma_m$ puede obtenerse por una búsqueda de línea. Esta visión explica por qué boosting no es simplemente “dar más peso a errores”: cada árbol es un paso de optimización de la pérdida elegida.

Para pérdida cuadrática, el gradiente negativo coincide con el residuo $y_i-F(x_i)$. Para logística, el pseudo-residuo depende de la diferencia entre etiqueta y probabilidad actual. Por eso cambiar `eval_metric` no siempre cambia la función objetivo que se optimiza; debes distinguir `objective` de la métrica que monitoreas.

## Qué añade XGBoost

XGBoost aproxima la pérdida con expansión de Taylor de segundo orden. Para una hoja con conjunto de observaciones $I_j$, se agregan gradientes $G_j=\sum_{i\in I_j}g_i$ y Hessianos $H_j=\sum_{i\in I_j}h_i$. Con regularización L2 $\lambda$ y penalización por hoja $\gamma$, el peso óptimo aproximado de la hoja es

$$
w_j^*=-\frac{G_j}{H_j+\lambda}.
$$

La ganancia de un split compara la puntuación de dos hojas hijas con la hoja original. Si la ganancia no supera $\gamma$, el split no se justifica. Esta relación permite interpretar `reg_lambda`, `gamma`, `min_child_weight` y profundidad como controles de complejidad que actúan en puntos distintos.

`max_depth` limita niveles; `min_child_weight` impide hojas con poca masa Hessiana; `subsample` y `colsample_bytree` inyectan aleatoriedad; `learning_rate` reduce cada paso; `n_estimators` fija el máximo de pasos. Los parámetros interactúan: bajar learning rate sin aumentar árboles causa subajuste; aumentar profundidad y hojas con pocos datos produce reglas frágiles.

## Qué cambia en LightGBM

LightGBM usa histogramas para agrupar valores continuos y crecimiento leaf-wise. En lugar de expandir todos los nodos del mismo nivel, elige la hoja con mayor ganancia. Puede reducir pérdida con menos splits, pero también crear ramas profundas que memoricen subgrupos. `num_leaves` es un control central; una regla orientativa es mantenerlo coherente con la profundidad, pero la validación manda. `min_child_samples`, `min_split_gain`, regularización y bagging ayudan a controlar hojas específicas.

## Protocolo correcto de early stopping

Separa entrenamiento, validación para early stopping y test final. El test no decide cuántos árboles entrenar. Durante ajuste, registra la métrica por iteración y conserva `best_iteration_`. Después puedes reentrenar en train+validation usando el número elegido, siempre que el test permanezca intacto. En series temporales, la validación debe ser posterior al entrenamiento; un split aleatorio puede filtrar régimen futuro.

Una curva con train mejorando y validación empeorando indica sobreajuste. Si ambas se estancan mal, el problema puede ser features, capacidad o tasa. Si early stopping ocurre en pocas iteraciones y varía mucho entre semillas, el aprendizaje es inestable.

## Benchmark profesional

El benchmark del módulo debe fijar: mismo conjunto de features, mismo split, mismo criterio de éxito, límites de threads y presupuesto comparable. Guarda tiempo de fit, inferencia en lote de 1,000 filas, tamaño serializado, mejor iteración, ROC AUC, PR AUC y calibración. Repite semillas porque los métodos usan muestreo y el split también introduce variación.

No elijas automáticamente el mayor AUC. Una mejora de 0.002 puede no justificar una dependencia nativa adicional, latencia, complejidad de explicación y mantenimiento. Escribe una tabla de decisión con pesos explícitos: desempeño, estabilidad, latencia, tamaño, facilidad de despliegue y capacidad de monitoreo.

