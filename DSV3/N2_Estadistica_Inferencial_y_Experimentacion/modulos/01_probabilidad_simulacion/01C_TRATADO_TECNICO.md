# Tratado técnico V3 — Probabilidad y simulación

## Mecanismo profundo

La probabilidad formaliza incertidumbre antes de observar datos y la simulación permite aproximar distribuciones cuando el cálculo cerrado es difícil. Monte Carlo requiere controlar semilla, número de repeticiones y error de simulación; una estimación estable no corrige un modelo probabilístico mal especificado.

## Supuestos y estructura del problema

### Espacio muestral

Define resultados posibles y eventos. Una probabilidad no tiene sentido sin especificar el experimento y la población.

**Supuesto operativo.** La información que alimenta Espacio muestral debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa semillas múltiples. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Probabilidad condicional

P(A|B) cambia el universo a casos donde B ocurrió. Confundir P(A|B) con P(B|A) causa errores diagnósticos.

**Supuesto operativo.** La información que alimenta Probabilidad condicional debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa convergencia por repeticiones. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Independencia

Dos eventos son independientes si conocer uno no cambia la probabilidad del otro. No se deduce de correlación cercana a cero.

**Supuesto operativo.** La información que alimenta Independencia debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa validar soporte. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Variables aleatorias

Asignan números a resultados. Distribución, esperanza y varianza describen comportamiento repetido, no garantizan un resultado individual.

**Supuesto operativo.** La información que alimenta Variables aleatorias debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comparar frecuencias con probabilidades. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Monte Carlo

Aproxima cantidades repitiendo simulaciones bajo supuestos explícitos. El error de simulación disminuye aproximadamente con la raíz del número de repeticiones.

**Supuesto operativo.** La información que alimenta Monte Carlo debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa revisar independencia. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Ley de los grandes números

La media muestral converge a la esperanza bajo condiciones; no afirma que una muestra finita será cercana ni que los datos sean independientes.

**Supuesto operativo.** La información que alimenta Ley de los grandes números debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa semillas múltiples. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Probabilidad condicional.

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Teorema de Bayes.

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Variabilidad respecto a la esperanza.

$$
\operatorname{Var}(X)=E[(X-E[X])^2]
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se simulan 20,000 periodos de 100 visitas con p=0.08. La distribución de conversiones muestra que observar 5 o 11 conversiones puede ser compatible con el mismo proceso. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **Markov:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Monte Carlo variance reduction:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Bayes:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **procesos de Poisson:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **copulas:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### semillas múltiples
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### convergencia por repeticiones
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### validar soporte
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### comparar frecuencias con probabilidades
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### revisar independencia
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
