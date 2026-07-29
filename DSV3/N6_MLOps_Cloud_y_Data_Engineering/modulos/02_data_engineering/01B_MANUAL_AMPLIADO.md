# Manual ampliado V3 — Data engineering para productos analíticos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Transacciones se convierten en archivos Parquet particionados por año/mes. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Contrato

**Propósito.** Esta etapa existe para que contrato sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **duplicate keys**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Extract

**Propósito.** Esta etapa existe para que extract sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **late data**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Watermark

**Propósito.** Esta etapa existe para que watermark sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **small files**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Transform

**Propósito.** Esta etapa existe para que transform sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **partial writes**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Partition write

**Propósito.** Esta etapa existe para que partition write sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **schema drift**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Quality

**Propósito.** Esta etapa existe para que quality sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **rerun**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Reconciliation

**Propósito.** Esta etapa existe para que reconciliation sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **duplicate keys**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Publish

**Propósito.** Esta etapa existe para que publish sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **late data**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo mover y transformar datos de forma idempotente, observable y reconciliable?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| duplicate keys | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar contrato; comparar con baseline y registrar la causa |

| late data | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar extract; comparar con baseline y registrar la causa |

| small files | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar watermark; comparar con baseline y registrar la causa |

| partial writes | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar transform; comparar con baseline y registrar la causa |

| schema drift | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar partition write; comparar con baseline y registrar la causa |

| rerun | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar quality; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,607 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: lakehouse_demo. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Batch e incremental: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Idempotencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Particionamiento: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Parquet: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Schema evolution: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Reconciliación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Lineage: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **DuckDB/Polars:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Spark:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Delta/Iceberg:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **CDC:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **orchestration:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
