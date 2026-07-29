# Manual ampliado V3 — Entrenamiento, regularización y diagnóstico de redes

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una MLP para regresión usa dropout, AdamW y early stopping. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Split

**Propósito.** Esta etapa existe para que split sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **train baja/val sube**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Normalización train

**Propósito.** Esta etapa existe para que normalización train sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gradient norms**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Dataloaders

**Propósito.** Esta etapa existe para que dataloaders sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **learning curves**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Modelo

**Propósito.** Esta etapa existe para que modelo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **seed variance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Optimizer

**Propósito.** Esta etapa existe para que optimizer sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dead ReLU**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Train/eval loop

**Propósito.** Esta etapa existe para que train/eval loop sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **NaN**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Checkpoint

**Propósito.** Esta etapa existe para que checkpoint sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **train baja/val sube**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Curvas

**Propósito.** Esta etapa existe para que curvas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gradient norms**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| train baja/val sube | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar split; comparar con baseline y registrar la causa |

| gradient norms | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar normalización train; comparar con baseline y registrar la causa |

| learning curves | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar dataloaders; comparar con baseline y registrar la causa |

| seed variance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar modelo; comparar con baseline y registrar la causa |

| dead ReLU | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar optimizer; comparar con baseline y registrar la causa |

| NaN | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar train/eval loop; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,010 caracteres de código ejecutable. Los métodos visibles son: torch. Los archivos producidos incluyen: regularized_mlp.pt. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Mini-batch: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Optimización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Learning rate: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Dropout: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Weight decay: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Early stopping: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Batch normalization: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **LR finder:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **cosine schedules:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **gradient clipping:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **label smoothing:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **ensembles:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
