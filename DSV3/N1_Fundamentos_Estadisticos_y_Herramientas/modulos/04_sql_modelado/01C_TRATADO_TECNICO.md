# Tratado técnico V3 — SQL analítico y modelado relacional

## Mecanismo profundo

El error más costoso en SQL analítico suele ser semántico: un join cambia el grano y multiplica importes. Antes de optimizar índices, hay que demostrar cardinalidades, reconciliar conteos y decidir en qué etapa agregar. Las funciones de ventana permiten cálculos relativos sin perder el detalle original.

## Supuestos y estructura del problema

### Modelo relacional

Las tablas representan entidades o hechos y se conectan mediante claves. La normalización reduce redundancia; los modelos analíticos priorizan consultas claras mediante hechos y dimensiones.

**Supuesto operativo.** La información que alimenta Modelo relacional debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa COUNT(*) frente a COUNT(DISTINCT clave). Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Cardinalidad de joins

Un join uno-a-muchos multiplica filas deliberadamente; un muchos-a-muchos puede inflar sumas. Antes y después del join se comparan conteos, claves y totales.

**Supuesto operativo.** La información que alimenta Cardinalidad de joins debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa sumas antes y después de joins. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Agregación

GROUP BY cambia el grano. Toda columna seleccionada debe agregarse o pertenecer al grupo; agregar antes o después del join produce resultados distintos.

**Supuesto operativo.** La información que alimenta Agregación debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa filas sin match. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### CTE y subconsultas

Las CTE expresan etapas lógicas y facilitan revisión. No garantizan materialización ni mejor rendimiento por sí mismas.

**Supuesto operativo.** La información que alimenta CTE y subconsultas debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa EXPLAIN QUERY PLAN. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Funciones de ventana

Calculan rankings, acumulados y rezagos sin colapsar filas. PARTITION BY define el grupo lógico y ORDER BY define el orden dentro del grupo.

**Supuesto operativo.** La información que alimenta Funciones de ventana debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa COUNT(*) frente a COUNT(DISTINCT clave). Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Plan de ejecución

El optimizador decide accesos, joins y orden. EXPLAIN permite detectar scans, índices ausentes y operaciones costosas.

**Supuesto operativo.** La información que alimenta Plan de ejecución debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa sumas antes y después de joins. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Este cociente no es malo por sí mismo; debe coincidir con la cardinalidad esperada.

$$
\text{multiplicación}=\frac{n_{después\ del\ join}}{n_{tabla\ base}}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Una CTE agrega ventas por tienda y mes. Otra CTE calcula DENSE_RANK y LAG; así se obtienen las tres tiendas principales y el cambio mensual sin reescribir la agregación. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **índices compuestos:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **particionamiento:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **SCD:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **modelos estrella:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **transacciones y aislamiento:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### COUNT(*) frente a COUNT(DISTINCT clave)
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### sumas antes y después de joins
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### filas sin match
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### EXPLAIN QUERY PLAN
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
