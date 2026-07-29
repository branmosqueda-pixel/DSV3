# Manual ampliado V3 — Embeddings y aprendizaje por transferencia

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un extractor visual se preentrena en clases de defecto y se adapta a tarea binaria con pocos parámetros. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Tarea origen

**Propósito.** Esta etapa existe para que tarea origen sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **random features baseline**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Checkpoint

**Propósito.** Esta etapa existe para que checkpoint sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **freeze vs fine-tune**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Freeze

**Propósito.** Esta etapa existe para que freeze sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **embedding collapse**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Head

**Propósito.** Esta etapa existe para que head sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **nearest neighbors**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Fine-tune opcional

**Propósito.** Esta etapa existe para que fine-tune opcional sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **domain mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Linear probe

**Propósito.** Esta etapa existe para que linear probe sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **random features baseline**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Shift

**Propósito.** Esta etapa existe para que shift sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **freeze vs fine-tune**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| random features baseline | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tarea origen; comparar con baseline y registrar la causa |

| freeze vs fine-tune | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar checkpoint; comparar con baseline y registrar la causa |

| embedding collapse | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar freeze; comparar con baseline y registrar la causa |

| nearest neighbors | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar head; comparar con baseline y registrar la causa |

| domain mismatch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar fine-tune opcional; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,265 caracteres de código ejecutable. Los métodos visibles son: torch. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Embedding: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Feature extractor: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Congelamiento: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Fine-tuning: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Domain shift: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Evaluación de representación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **contrastive learning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **sentence transformers:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **parameter-efficient tuning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **distillation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **multimodal:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
