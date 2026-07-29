# Tratado técnico V3 — Producto y Decision Science

## Mecanismo profundo

Decision Science parte del valor esperado y del comportamiento que una política cambia. Predecir riesgo no equivale a estimar uplift. Un árbol de métricas conecta north star, drivers y guardrails; el umbral debe responder a costos y capacidad.

## Supuestos y estructura del problema

### Metric tree

Descompone north star en drivers y guardrails, conectando acciones con resultados.

**Supuesto operativo.** La información que alimenta Metric tree debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa proxy metric. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Opportunity sizing

Estima techo de valor antes de modelar: población, incidencia, efecto alcanzable y margen.

**Supuesto operativo.** La información que alimenta Opportunity sizing debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cannibalization. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Prediction vs decision

Predecir riesgo no demuestra que una intervención cambie el resultado.

**Supuesto operativo.** La información que alimenta Prediction vs decision debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa intervention harm. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Expected value

Combina probabilidad, efecto, beneficio y costo por acción.

**Supuesto operativo.** La información que alimenta Expected value debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa capacity. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Threshold policy

Selecciona casos donde valor esperado es positivo y respeta capacidad.

**Supuesto operativo.** La información que alimenta Threshold policy debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa calibration. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Guardrails

Evitan que optimización aumente quejas, descuentos innecesarios o inequidad.

**Supuesto operativo.** La información que alimenta Guardrails debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa selection effects. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### North star

Debe reflejar valor sostenible y ser difícil de manipular por cambios cosméticos.

**Supuesto operativo.** La información que alimenta North star debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa proxy metric. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Feedback loop

La política cambia datos futuros y etiquetas; exploración y experimentación preservan aprendizaje.

**Supuesto operativo.** La información que alimenta Feedback loop debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cannibalization. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Valor esperado simplificado.

$$
EV(action\mid x)=p(event\mid x)\times effect\times benefit-cost
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Política con restricción.

$$
Valor\ total=\sum_i\max(0,EV_i)\quad sujeto\ a\ capacidad
$$

Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Una intervención cuesta 20 MXN y evita una pérdida de 300 MXN cuando funciona. Si la probabilidad de evento es $p$ y la intervención reduce el riesgo en 15% relativo, el beneficio esperado simplificado es $p\times0.15\times300-20$. El umbral de indiferencia es $p=20/(45)=0.444$. Este umbral no puede derivarse de AUC; requiere efecto de intervención y costos.

## Alternativas y trade-offs

- **uplift modeling:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **optimization:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **causal bandits:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **marketplace metrics:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **long-term effects:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### proxy metric
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### cannibalization
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### intervention harm
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### capacity
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### calibration
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### selection effects
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Antes de modelar: tamaño de oportunidad

Calcula población, incidencia, pérdida por evento y reducción plausible. Si 50,000 clientes tienen churn 3.5%, ocurren 1,750 eventos/mes. Una intervención que reduce 8% relativo evita 140. Con margen 420, beneficio bruto 58,800. Si contactar 7,500 cuesta 262,500, la política destruye valor aun con modelo perfecto bajo esos supuestos. Esto obliga a revisar target rate, costo, efecto o beneficio.

## Riesgo no es uplift

$p(churn|x)$ prioriza alto riesgo, pero los de mayor riesgo pueden ser imposibles de retener. Uplift estima diferencia $E[Y(1)-Y(0)|X=x]$. La decisión correcta actúa donde la intervención cambia resultado y genera valor. Cuando no hay datos experimentales, el modelo de riesgo es un proxy que debe probarse.

## Umbral económico

Si beneficio por evento evitado es B, efecto de intervención conditional es e y costo C, actúa cuando $p\times e\times B>C$. Si existe capacidad k, ordena por valor incremental y toma top-k positivos, considerando diversidad o fairness. Calibración importa porque el valor usa magnitud probabilística.

## Árbol de métricas

North star se descompone en drivers controlables. Guardrails protegen salud. Métricas diagnósticas explican cambios pero no reemplazan resultado. Para retención: margen retenido = clientes activos × tasa de retención × margen medio. Un modelo puede mejorar recall y empeorar margen por descuentos excesivos.

## Aprendizaje de producto

Instrumenta asignación, acción, exposición y outcome. Mantén holdout para medir efecto. La política cambia distribución: solo contactados reciben intervención y etiquetas de resultado; sin exploración, no aprendes sobre otros. Rollout progresivo con experimento responde si el producto crea valor.

