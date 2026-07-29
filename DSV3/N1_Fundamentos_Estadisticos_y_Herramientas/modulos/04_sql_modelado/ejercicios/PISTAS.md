# Pistas progresivas — SQL, SQLite, DuckDB y modelado analítico

Usa una pista por vez. Escribe qué intentaste antes de abrir la siguiente.

## Ejercicio 1

Construye una tabla con columnas: concepto, definición, entrada, salida, supuesto, ejemplo y contraejemplo.

## Ejercicio 2

Empieza por la unidad de observación. Una validación debe poder expresarse como una condición booleana o una prueba.

## Ejercicio 3

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Inspecciona las tablas de `ds_senior.db` y dibuja la cardinalidad entre transacciones, productos, tiendas, clientes y promociones.

## Ejercicio 4

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Escribe consultas con CTE para ventas netas mensuales por región, ticket promedio por canal y clientes activos por mes.

## Ejercicio 5

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Usa funciones de ventana para ranking de productos por tienda, venta acumulada y variación contra el mes anterior.

## Ejercicio 6

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Demuestra un join que multiplica filas, explica la cardinalidad incorrecta y corrígelo antes de agregar.

## Ejercicio 7

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Propón un esquema estrella con una tabla de hechos y dimensiones; incluye grano, claves y medidas aditivas/no aditivas.

## Ejercicio 8

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: joins, CTE, window functions, modelo estrella, índices.

Segunda pista: Compara `EXPLAIN QUERY PLAN` antes y después de un índice útil y registra tiempo en SQLite y DuckDB para una consulta equivalente.

## Síntesis

No elijas el método por la métrica más alta sin considerar estabilidad, costo, disponibilidad de variables y posibilidad de acción.
