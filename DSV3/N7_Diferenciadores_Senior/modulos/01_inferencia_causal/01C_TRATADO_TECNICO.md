# Tratado técnico V3 — Inferencia causal aplicada

## Mecanismo profundo

Inferencia causal define resultados potenciales y un estimando antes de elegir método. Ajustar por covariables solo identifica un efecto si confusión relevante está bloqueada, existe overlap y no se controla un collider. Balance y sensibilidad son evidencia, no prueba absoluta de ignorabilidad.

## Supuestos y estructura del problema

### Resultados potenciales

Cada unidad tiene Y(1) y Y(0), pero solo observamos uno. El efecto individual no es observable sin supuestos.

**Supuesto operativo.** La información que alimenta Resultados potenciales debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa love plot. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Estimando

ATE, ATT y CATE responden poblaciones distintas. Debe elegirse antes del método.

**Supuesto operativo.** La información que alimenta Estimando debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa propensity overlap. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Confounding

Una causa común de tratamiento y resultado abre una ruta espuria.

**Supuesto operativo.** La información que alimenta Confounding debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa effective sample size. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### DAG

Representa supuestos causales y ayuda a decidir ajustes. No se aprende solo de correlaciones.

**Supuesto operativo.** La información que alimenta DAG debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa placebo outcomes. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Ignorabilidad

Tras condicionar covariables, tratamiento es independiente de resultados potenciales; no es verificable completamente.

**Supuesto operativo.** La información que alimenta Ignorabilidad debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa negative controls. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Positividad

Cada perfil debe tener probabilidad no nula de ambos tratamientos. Pesos extremos revelan violación práctica.

**Supuesto operativo.** La información que alimenta Positividad debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa pretrends. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Propensity score

Resume P(T=1|X) para balance, no predicción del resultado. Un AUC alto puede indicar mala superposición.

**Supuesto operativo.** La información que alimenta Propensity score debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa love plot. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### IPTW

Crea pseudopoblación ponderada; requiere estabilización, truncamiento y errores adecuados.

**Supuesto operativo.** La información que alimenta IPTW debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa propensity overlap. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### DiD

Compara cambios de tratados/control bajo tendencias paralelas; event study examina pretrends.

**Supuesto operativo.** La información que alimenta DiD debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa effective sample size. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Sensibilidad

Evalúa cuánto confounding no observado alteraría la conclusión; no prueba ausencia de confounding.

**Supuesto operativo.** La información que alimenta Sensibilidad debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa placebo outcomes. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Efecto promedio.

$$
ATE=E[Y(1)-Y(0)]
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Propensity score.

$$
e(X)=P(T=1\mid X)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Pesos IPTW no estabilizados.

$$
w_i=\frac{T_i}{e(X_i)}+\frac{1-T_i}{1-e(X_i)}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Diferencias en diferencias.

$$
\hat\tau_{DiD}=(\bar Y_{T,post}-\bar Y_{T,pre})-(\bar Y_{C,post}-\bar Y_{C,pre})
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Si la campaña se asigna más a clientes con engagement alto, la diferencia cruda mezcla efecto y selección. Supón gasto medio 140 para tratados y 110 para no tratados: diferencia 30. Tras ponderar para equilibrar engagement e ingreso, la diferencia baja a 12. El estimando cambió de asociación observada a una aproximación del ATE bajo ignorabilidad, positividad y modelo de propensity adecuados. La reducción no demuestra que 12 sea “verdadero”; obliga a inspeccionar balance, pesos extremos y sensibilidad.

## Alternativas y trade-offs

- **doubly robust:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **TMLE:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **IV:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **RDD:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **synthetic controls:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **causal forests:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### love plot
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### propensity overlap
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### effective sample size
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### placebo outcomes
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### negative controls
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### pretrends
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## El problema fundamental

Para una unidad i existen dos resultados potenciales: $Y_i(1)$ bajo tratamiento y $Y_i(0)$ sin tratamiento. Solo observamos $Y_i=T_iY_i(1)+(1-T_i)Y_i(0)$. La diferencia individual es contrafactual. La identificación consiste en conectar distribuciones observables con un estimando causal mediante supuestos de diseño.

ATE promedia sobre población; ATT sobre tratados. Si la campaña se dirige a clientes elegibles de alto engagement, ATT puede ser la pregunta operativa y ATE requerir extrapolación a perfiles nunca tratados.

## DAG y ajuste

En un DAG, una ruta de backdoor conecta tratamiento y resultado entrando por una flecha hacia tratamiento. Ajustar un conjunto que bloquea todas esas rutas identifica bajo el criterio backdoor. Ajustar mediadores elimina parte del efecto total; ajustar colisionadores abre asociaciones. La selección de covariables debe partir de conocimiento del proceso, no de p-valores.

Ejemplo: engagement → campaña, engagement → gasto. Engagement es confundidor. Campaña → visita web → gasto: visita es mediador si buscamos efecto total. Campaña → apertura de email ← interés: apertura puede ser colisionador.

## Propensity y overlap

El propensity no demuestra ignorabilidad. Sirve para diseñar comparación y diagnosticar soporte. Grafica distribuciones por tratamiento. Si e(X)≈1 para tratados y no hay controles similares, el efecto en esa región no está identificado sin extrapolación. Trimming cambia la población objetivo y debe declararse.

Después de weighting, calcula standardized mean differences, no pruebas de significancia de balance: con n grande cualquier diferencia pequeña es “significativa”. Un objetivo frecuente es |SMD|<0.1, contextual. Revisa pesos máximos y effective sample size

$$
ESS=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
$$

Pesos extremos reducen información y elevan varianza. Pesos estabilizados o truncados mejoran estabilidad a costa de modificar estimación.

## Estimadores robustos

Outcome regression ajusta $E[Y|T,X]$; IPTW modela tratamiento. Un estimador doubly robust combina ambos y es consistente si al menos uno está correctamente especificado bajo condiciones. Cross-fitting reduce sobreajuste cuando se usan ML flexibles. Aun así, ningún algoritmo corrige confounding no medido.

## Diferencias en diferencias

DiD identifica efecto con tendencias paralelas contrafactuales: sin tratamiento, cambio promedio de tratados habría igualado control. No se prueba mirando dos puntos previos; múltiples preperiodos y event study pueden falsificar tendencias divergentes, aunque no garantizan. Anticipación y cambios concomitantes invalidan.

Con adopción escalonada y efectos heterogéneos, TWFE clásico puede combinar comparaciones con pesos negativos. Métodos por cohortes son preferibles.

## Sensibilidad y falsificación

Negative control outcome no debería responder al tratamiento; negative control exposure no debería causar resultado. Placebo temporal aplica tratamiento antes de ocurrir. Sensibilidad cuantifica qué fuerza de confundidor revertiría efecto. Presentar estos resultados es parte de una conclusión causal, no un anexo opcional.

