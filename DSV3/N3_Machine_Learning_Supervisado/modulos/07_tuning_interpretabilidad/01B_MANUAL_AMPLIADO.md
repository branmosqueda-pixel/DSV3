# Manual ampliado V3 — Tuning e interpretabilidad

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se optimiza un bosque por average precision y se necesita justificar qué señales usa. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Baseline y presupuesto

**Propósito.** Esta etapa existe para que baseline y presupuesto sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **train vs CV**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Search space

**Propósito.** Esta etapa existe para que search space sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **parameter importance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Cv

**Propósito.** Esta etapa existe para que CV sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **repeated CV**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Registro de trials

**Propósito.** Esta etapa existe para que registro de trials sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **permutation importance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Test final

**Propósito.** Esta etapa existe para que test final sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **SHAP dependence**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Shap

**Propósito.** Esta etapa existe para que SHAP sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **correlated features**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Estabilidad y límites

**Propósito.** Esta etapa existe para que estabilidad y límites sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **train vs CV**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| train vs CV | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline y presupuesto; comparar con baseline y registrar la causa |

| parameter importance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar search space; comparar con baseline y registrar la causa |

| repeated CV | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar CV; comparar con baseline y registrar la causa |

| permutation importance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar registro de trials; comparar con baseline y registrar la causa |

| SHAP dependence | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar test final; comparar con baseline y registrar la causa |

| correlated features | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar SHAP; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,799 caracteres de código ejecutable. Los métodos visibles son: RandomForestClassifier. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Espacio de búsqueda: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Random search: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Optimización bayesiana: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Nested validation: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica SHAP: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Importancia global/local: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **Optuna pruning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **multi-objective tuning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **ALE:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **counterfactuals:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **model debugging:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
