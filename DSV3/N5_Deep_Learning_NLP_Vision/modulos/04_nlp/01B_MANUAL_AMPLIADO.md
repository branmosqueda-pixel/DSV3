# Manual ampliado V3 — Procesamiento de lenguaje natural

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Reseñas de productos se clasifican por sentimiento. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Contrato de texto

**Propósito.** Esta etapa existe para que contrato de texto sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **vocabulario OOV**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Deduplicación

**Propósito.** Esta etapa existe para que deduplicación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **duplicados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Split

**Propósito.** Esta etapa existe para que split sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **source leakage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Baseline

**Propósito.** Esta etapa existe para que baseline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **short texts**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Vectorización dentro pipeline

**Propósito.** Esta etapa existe para que vectorización dentro pipeline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **negation**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Métricas

**Propósito.** Esta etapa existe para que métricas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **class balance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Errores

**Propósito.** Esta etapa existe para que errores sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **vocabulario OOV**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| vocabulario OOV | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar contrato de texto; comparar con baseline y registrar la causa |

| duplicados | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar deduplicación; comparar con baseline y registrar la causa |

| source leakage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar split; comparar con baseline y registrar la causa |

| short texts | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline; comparar con baseline y registrar la causa |

| negation | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar vectorización dentro pipeline; comparar con baseline y registrar la causa |

| class balance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,565 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, Pipeline. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Tokenización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica TF-IDF: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Sparsity: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Preprocesamiento: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Split: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Evaluación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Interpretación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **transformers:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **fine-tuning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **retrieval:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **prompt evaluation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **LLM safety:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
