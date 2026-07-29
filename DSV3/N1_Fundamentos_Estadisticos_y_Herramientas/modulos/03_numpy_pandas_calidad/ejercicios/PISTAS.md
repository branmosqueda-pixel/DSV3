# Pistas progresivas — NumPy, pandas y calidad de datos

Usa una pista por vez. Escribe qué intentaste antes de abrir la siguiente.

## Ejercicio 1

Construye una tabla con columnas: concepto, definición, entrada, salida, supuesto, ejemplo y contraejemplo.

## Ejercicio 2

Empieza por la unidad de observación. Una validación debe poder expresarse como una condición booleana o una prueba.

## Ejercicio 3

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Perfila `wine_transactions_raw.csv`: forma, unidad de observación, tipos, nulos, duplicados exactos, duplicados por clave y rangos de fechas.

## Ejercicio 4

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Construye un contrato con al menos diez reglas: unicidad de `transaction_id`, cantidades positivas, descuentos entre 0 y 1, claves existentes y coherencia de importes.

## Ejercicio 5

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Corrige tipos y estandariza categorías sin sobrescribir el archivo raw; conserva una tabla de excepciones con regla, fila y valor problemático.

## Ejercicio 6

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Reconcilia transacciones con productos, tiendas y clientes; mide `left_only` en cada join y explica si cada ausencia es error o condición válida.

## Ejercicio 7

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Compara una transformación con `apply` contra una vectorizada y registra tiempo y equivalencia de resultados.

## Ejercicio 8

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: vectorización, joins, groupby, missing data, duplicados, tipos.

Segunda pista: Produce `wine_transactions_clean_v2.csv`, un diccionario y un reporte con conteos antes/después; no elimines registros sin una razón documentada.

## Síntesis

No elijas el método por la métrica más alta sin considerar estabilidad, costo, disponibilidad de variables y posibilidad de acción.
