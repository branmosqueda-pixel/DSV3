# Casos resueltos y derivaciones — SQL analítico y modelado relacional

## Caso 1. Resolución guiada del problema central

**Contexto:** Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.

**Pregunta:** ¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Una CTE agrega ventas por tienda y mes. Otra CTE calcula DENSE_RANK y LAG; así se obtienen las tres tiendas principales y el cambio mensual sin reescribir la agregación.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Modelo relacional, Cardinalidad de joins, Agregación. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con índices compuestos. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Este cociente no es malo por sí mismo; debe coincidir con la cardinalidad esperada.

$$
\text{multiplicación}=\frac{n_{después\ del\ join}}{n_{tabla\ base}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Inspecciona las tablas de `ds_senior.db` y dibuja la cardinalidad entre transacciones, productos, tiendas, clientes y promociones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Escribe consultas con CTE para ventas netas mensuales por región, ticket promedio por canal y clientes activos por mes.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Usa funciones de ventana para ranking de productos por tienda, venta acumulada y variación contra el mes anterior.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Demuestra un join que multiplica filas, explica la cardinalidad incorrecta y corrígelo antes de agregar.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Propón un esquema estrella con una tabla de hechos y dimensiones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Compara `EXPLAIN QUERY PLAN` antes y después de un índice útil y registra tiempo en SQLite y DuckDB para una consulta equivalente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Modelo relacional aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cardinalidad de joins aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Agregación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de CTE y subconsultas aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Funciones de ventana aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Plan de ejecución aunque la métrica global fuera buena?
