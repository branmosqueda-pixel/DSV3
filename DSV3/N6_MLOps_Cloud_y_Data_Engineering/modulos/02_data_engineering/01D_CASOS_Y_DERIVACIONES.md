# Casos resueltos y derivaciones — Data engineering para productos analíticos

## Caso 1. Resolución guiada del problema central

**Contexto:** Transacciones se convierten en archivos Parquet particionados por año/mes.

**Pregunta:** ¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** La tabla se escribe por partición reemplazable y se vuelve a leer. Conteos y suma neta deben coincidir exactamente.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Batch e incremental, Idempotencia, Particionamiento. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con DuckDB/Polars. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Control de reconciliación monetaria.

$$
\Delta_{monto}=\sum origen-\sum destino
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define esquema, clave, partición y política de actualización para transacciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Convierte CSV a Parquet particionado por año/mes y valida conteos/sumas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Implementa pipeline equivalente en pandas, Polars lazy y DuckDB.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Mide tiempo y memoria con datos multiplicados localmente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea carga incremental idempotente y manejo de archivos tardíos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Ejecuta una versión PySpark limitada y explica cuándo el overhead no se justifica en 16 GB RAM.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Batch e incremental aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Idempotencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Particionamiento aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Parquet aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Schema evolution aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Reconciliación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Lineage aunque la métrica global fuera buena?
