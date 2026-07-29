# Manual ampliado V3 — PyTorch, tensores y autograd

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una regresión mínima permite observar forward, loss, backward y actualización. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Shapes y dtypes

**Propósito.** Esta etapa existe para que shapes y dtypes sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **grad is None**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Forward

**Propósito.** Esta etapa existe para que forward sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **NaN**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Loss

**Propósito.** Esta etapa existe para que loss sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **device mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Zero_grad

**Propósito.** Esta etapa existe para que zero_grad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **broadcasting**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Backward

**Propósito.** Esta etapa existe para que backward sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gradient accumulation**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Step

**Propósito.** Esta etapa existe para que step sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **grad is None**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Eval/no_grad

**Propósito.** Esta etapa existe para que eval/no_grad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **NaN**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| grad is None | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar shapes y dtypes; comparar con baseline y registrar la causa |

| NaN | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar forward; comparar con baseline y registrar la causa |

| device mismatch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar loss; comparar con baseline y registrar la causa |

| broadcasting | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar zero_grad; comparar con baseline y registrar la causa |

| gradient accumulation | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar backward; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,236 caracteres de código ejecutable. Los métodos visibles son: torch. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Tensor: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Grafo dinámico: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Autograd: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Parámetro: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Device: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Determinismo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **custom autograd:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **mixed precision:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **distributed tensors:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **compilation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **profiling:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
