# Manual ampliado V3 — Forecasting y backtesting

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se pronostican 28 días de ventas y se comparan último valor, estacional ingenuo y SARIMAX. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Horizonte y cutoff

**Propósito.** Esta etapa existe para que horizonte y cutoff sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residuales autocorrelados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Baselines

**Propósito.** Esta etapa existe para que baselines sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **coverage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Features conocidas

**Propósito.** Esta etapa existe para que features conocidas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **drift**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Backtests

**Propósito.** Esta etapa existe para que backtests sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **holiday effects**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Métricas por horizonte

**Propósito.** Esta etapa existe para que métricas por horizonte sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **bias acumulado**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Intervalos

**Propósito.** Esta etapa existe para que intervalos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residuales autocorrelados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Retraining policy

**Propósito.** Esta etapa existe para que retraining policy sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **coverage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| residuales autocorrelados | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar horizonte y cutoff; comparar con baseline y registrar la causa |

| coverage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baselines; comparar con baseline y registrar la causa |

| drift | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar features conocidas; comparar con baseline y registrar la causa |

| holiday effects | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar backtests; comparar con baseline y registrar la causa |

| bias acumulado | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas por horizonte; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,622 caracteres de código ejecutable. Los métodos visibles son: SARIMAX, statsmodels. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Horizonte: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Baseline naïve: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Backtesting: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica ARIMA: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica SARIMAX: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Intervalos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Métricas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **Prophet:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **gradient boosting with lags:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **hierarchical forecasting:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **intermittent demand:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **probabilistic forecasts:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
