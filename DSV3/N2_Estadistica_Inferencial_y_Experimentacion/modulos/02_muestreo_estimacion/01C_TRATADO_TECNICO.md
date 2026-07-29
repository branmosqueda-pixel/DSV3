# Tratado técnico V3 — Muestreo, estimadores e intervalos

## Mecanismo profundo

La precisión depende del diseño de muestreo, no solo del tamaño. Estratos, conglomerados y probabilidades desiguales alteran varianzas y pesos. Un intervalo responde al procedimiento de repetición bajo supuestos; no significa que exista una probabilidad posterior de 95% sobre un parámetro fijo.

## Supuestos y estructura del problema

### Población objetivo

Es el conjunto sobre el que se pretende concluir. El marco muestral es la lista accesible; su diferencia crea sesgo de cobertura.

**Supuesto operativo.** La información que alimenta Población objetivo debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comparar composición muestra/población. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Diseño de muestreo

Aleatorio simple, estratificado y por conglomerados producen distintas probabilidades de inclusión y varianzas.

**Supuesto operativo.** La información que alimenta Diseño de muestreo debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa effective sample size. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Estimador

Es una regla aplicada a la muestra. Sesgo, varianza y error cuadrático medio describen su comportamiento en repeticiones hipotéticas.

**Supuesto operativo.** La información que alimenta Estimador debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cluster robust SE. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Error estándar

Mide variabilidad del estimador, no dispersión de observaciones. Disminuye con n cuando las observaciones aportan información independiente.

**Supuesto operativo.** La información que alimenta Error estándar debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa bootstrap por unidad correcta. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Intervalo de confianza

Procedimiento que, repetido, cubre el parámetro con cierta frecuencia. No significa probabilidad posterior del parámetro bajo interpretación frecuentista.

**Supuesto operativo.** La información que alimenta Intervalo de confianza debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa sensibilidad a pesos. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Bootstrap

Re-muestrea la muestra para aproximar la distribución del estimador. Puede fallar con muestras pequeñas, dependencias o extremos no representados.

**Supuesto operativo.** La información que alimenta Bootstrap debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comparar composición muestra/población. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Para muestreo independiente simple.

$$
SE(\bar X)=\frac{s}{\sqrt{n}}
$$

Verifica unidades: la raíz devuelve la escala original cuando proviene de una suma de cuadrados. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Compromiso entre sesgo y varianza.

$$
MSE(\hat\theta)=\operatorname{Var}(\hat\theta)+\operatorname{Bias}(\hat\theta)^2
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se compara muestra aleatoria con muestra estratificada por canal y se calcula un intervalo bootstrap de la media de venta. Luego se seleccionan tiendas completas para observar el efecto de conglomerados. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **Horvitz-Thompson:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **finite population correction:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **survey calibration:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **bootstrap por clusters:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **missing not at random:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### comparar composición muestra/población
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### effective sample size
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### cluster robust SE
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### bootstrap por unidad correcta
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### sensibilidad a pesos
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
