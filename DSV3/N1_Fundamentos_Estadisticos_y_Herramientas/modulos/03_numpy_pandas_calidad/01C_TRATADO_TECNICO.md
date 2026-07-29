# Tratado técnico V3 — NumPy, pandas y calidad de datos

## Mecanismo profundo

La limpieza profesional conserva un balance de masas: filas recibidas, aceptadas, rechazadas y motivos. Una coerción a NaN es una decisión que debe medirse. Eliminar duplicados exige definir primero el grano; de otro modo se pueden borrar eventos legítimos o conservar duplicaciones contables.

## Supuestos y estructura del problema

### Vectorización

NumPy y pandas operan sobre arreglos completos. La vectorización suele ser más rápida y más declarativa que iterar filas, pero requiere comprender alineación e índices.

**Supuesto operativo.** La información que alimenta Vectorización debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa verificar unicidad de ID. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Tipos y coerción

Un dtype object puede mezclar números, texto y nulos. La conversión con errors="coerce" debe ir acompañada de conteo y destino de los valores convertidos a NaN.

**Supuesto operativo.** La información que alimenta Tipos y coerción debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comparar suma monetaria antes y después. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Grano y clave

Antes de eliminar duplicados hay que definir qué representa una fila y qué columnas identifican un evento. Dos filas iguales pueden ser transacciones legítimas; dos IDs iguales pueden ser una duplicación crítica.

**Supuesto operativo.** La información que alimenta Grano y clave debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa inspeccionar coerciones a nulo. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Validez, completitud y consistencia

La calidad no es una única puntuación. Una columna puede estar completa y ser inválida; dos tablas pueden ser válidas por separado e inconsistentes al relacionarlas.

**Supuesto operativo.** La información que alimenta Validez, completitud y consistencia debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa probar valores frontera 0 y 1 en descuentos. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Rechazados

Eliminar filas silenciosamente destruye trazabilidad. Un pipeline profesional conserva aceptados, rechazados y motivo de rechazo.

**Supuesto operativo.** La información que alimenta Rechazados debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa verificar unicidad de ID. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Alineación

pandas alinea Series por índice. Esto es útil, pero puede generar NaN o resultados inesperados cuando se asume posición en lugar de etiqueta.

**Supuesto operativo.** La información que alimenta Alineación debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comparar suma monetaria antes y después. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### La tasa debe acompañarse con motivos; un porcentaje bajo puede esconder errores concentrados en un segmento importante.

$$
\text{tasa de rechazo}=\frac{n_{rechazadas}}{n_{entrada}}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se perfilan tipos, cardinalidad y nulos del archivo crudo. Después se convierten fechas y números, se deduplican IDs bajo una regla explícita y se separan filas inválidas sin borrarlas. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **nullable dtypes:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Arrow:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **pandera o Great Expectations:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **procesamiento por chunks:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **optimización de memoria:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### verificar unicidad de ID
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### comparar suma monetaria antes y después
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### inspeccionar coerciones a nulo
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### probar valores frontera 0 y 1 en descuentos
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
