# Manual ampliado V3 — Producto y Decision Science

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un modelo de churn debe decidir a quién contactar bajo costo y capacidad limitada. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Decision statement

**Propósito.** Esta etapa existe para que decision statement sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **proxy metric**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Metric tree

**Propósito.** Esta etapa existe para que metric tree sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cannibalization**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Baseline process

**Propósito.** Esta etapa existe para que baseline process sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **intervention harm**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Opportunity size

**Propósito.** Esta etapa existe para que opportunity size sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **capacity**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Policy

**Propósito.** Esta etapa existe para que policy sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **calibration**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Guardrails

**Propósito.** Esta etapa existe para que guardrails sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **selection effects**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Experiment

**Propósito.** Esta etapa existe para que experiment sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **proxy metric**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Rollout

**Propósito.** Esta etapa existe para que rollout sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cannibalization**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo conectar una predicción con una intervención, una métrica y valor económico?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| proxy metric | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar decision statement; comparar con baseline y registrar la causa |

| cannibalization | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar metric tree; comparar con baseline y registrar la causa |

| intervention harm | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline process; comparar con baseline y registrar la causa |

| capacity | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar opportunity size; comparar con baseline y registrar la causa |

| calibration | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar policy; comparar con baseline y registrar la causa |

| selection effects | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar guardrails; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,897 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: product_metric_tree.json. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Metric tree: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Opportunity sizing: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Prediction vs decision: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Expected value: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Threshold policy: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Guardrails: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica North star: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Feedback loop: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **uplift modeling:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **optimization:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **causal bandits:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **marketplace metrics:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **long-term effects:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
