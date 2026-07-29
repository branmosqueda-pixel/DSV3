# Manual ampliado V3 — Visión por computadora con CNN

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Imágenes sintéticas de botellas se clasifican por defecto. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Auditar imágenes

**Propósito.** Esta etapa existe para que auditar imágenes sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **class imbalance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Split

**Propósito.** Esta etapa existe para que split sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **duplicates**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Transform

**Propósito.** Esta etapa existe para que transform sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **resolution**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Dataloader

**Propósito.** Esta etapa existe para que dataloader sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **augmentation leakage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Cnn

**Propósito.** Esta etapa existe para que CNN sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **saliency**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Loop

**Propósito.** Esta etapa existe para que loop sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **latency**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Confusión

**Propósito.** Esta etapa existe para que confusión sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **class imbalance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Errores visuales

**Propósito.** Esta etapa existe para que errores visuales sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **duplicates**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| class imbalance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar auditar imágenes; comparar con baseline y registrar la causa |

| duplicates | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar split; comparar con baseline y registrar la causa |

| resolution | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar transform; comparar con baseline y registrar la causa |

| augmentation leakage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar dataloader; comparar con baseline y registrar la causa |

| saliency | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar CNN; comparar con baseline y registrar la causa |

| latency | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar loop; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,027 caracteres de código ejecutable. Los métodos visibles son: torch. Los archivos producidos incluyen: bottle_defect_cnn.pt. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Imagen tensor: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Convolución: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Receptive field: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Pooling: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Augmentation: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Split por origen: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Métricas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **ResNet:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **object detection:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **segmentation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **self-supervised:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **vision transformers:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
