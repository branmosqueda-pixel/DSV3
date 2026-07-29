# Manual ampliado V3 — Ensembles, XGBoost y LightGBM

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Mismo split y features

**Propósito.** Esta etapa existe para que mismo split y features sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas train-valid**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Baseline lineal o forest simple

**Propósito.** Esta etapa existe para que baseline lineal o forest simple sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **best_iteration**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Presupuesto de iteraciones

**Propósito.** Esta etapa existe para que presupuesto de iteraciones sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sensibilidad learning_rate/trees**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Early stopping con validación

**Propósito.** Esta etapa existe para que early stopping con validación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **overfit por hojas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Métricas y recursos

**Propósito.** Esta etapa existe para que métricas y recursos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **importancia inestable**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Semillas

**Propósito.** Esta etapa existe para que semillas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **latencia batch vs online**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Selección documentada

**Propósito.** Esta etapa existe para que selección documentada sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas train-valid**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| curvas train-valid | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar mismo split y features; comparar con baseline y registrar la causa |

| best_iteration | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline lineal o forest simple; comparar con baseline y registrar la causa |

| sensibilidad learning_rate/trees | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar presupuesto de iteraciones; comparar con baseline y registrar la causa |

| overfit por hojas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar early stopping con validación; comparar con baseline y registrar la causa |

| importancia inestable | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas y recursos; comparar con baseline y registrar la causa |

| latencia batch vs online | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar semillas; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 3,333 caracteres de código ejecutable. Los métodos visibles son: RandomForestClassifier, XGBClassifier, LGBMClassifier. Los archivos producidos incluyen: ensemble_benchmark.csv, ensemble_stability.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Bagging: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Random Forest: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Boosting aditivo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Shrinkage: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica XGBoost: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica LightGBM: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Early stopping: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Benchmark sistémico: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **DART:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **monotonic constraints:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **class imbalance:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **GPU:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **histogram algorithms:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **calibration after boosting:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
