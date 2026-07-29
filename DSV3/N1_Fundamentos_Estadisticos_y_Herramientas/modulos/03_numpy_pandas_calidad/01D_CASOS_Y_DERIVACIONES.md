# Casos resueltos y derivaciones — NumPy, pandas y calidad de datos

## Caso 1. Resolución guiada del problema central

**Contexto:** El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.

**Pregunta:** ¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se perfilan tipos, cardinalidad y nulos del archivo crudo. Después se convierten fechas y números, se deduplican IDs bajo una regla explícita y se separan filas inválidas sin borrarlas.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Vectorización, Tipos y coerción, Grano y clave. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con nullable dtypes. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### La tasa debe acompañarse con motivos; un porcentaje bajo puede esconder errores concentrados en un segmento importante.

$$
\text{tasa de rechazo}=\frac{n_{rechazadas}}{n_{entrada}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Perfila `wine_transactions_raw.csv`: forma, unidad de observación, tipos, nulos, duplicados exactos, duplicados por clave y rangos de fechas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Construye un contrato con al menos diez reglas: unicidad de `transaction_id`, cantidades positivas, descuentos entre 0 y 1, claves existentes y coherencia de importes.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Corrige tipos y estandariza categorías sin sobrescribir el archivo raw.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Reconcilia transacciones con productos, tiendas y clientes.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Compara una transformación con `apply` contra una vectorizada y registra tiempo y equivalencia de resultados.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Produce `wine_transactions_clean_v2.csv`, un diccionario y un reporte con conteos antes/después.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Vectorización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Tipos y coerción aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Grano y clave aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Validez, completitud y consistencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Rechazados aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Alineación aunque la métrica global fuera buena?
