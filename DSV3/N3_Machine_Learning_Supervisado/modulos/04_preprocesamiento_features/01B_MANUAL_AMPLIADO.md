# Manual ampliado V3 — Preprocesamiento y feature engineering

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Clasificar columnas

**Propósito.** Esta etapa existe para que clasificar columnas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **nulos después de transform**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Contratos

**Propósito.** Esta etapa existe para que contratos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dimensión**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Pipeline

**Propósito.** Esta etapa existe para que pipeline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **categorías desconocidas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Fit solo train

**Propósito.** Esta etapa existe para que fit solo train sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **drift de escala**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Unknown categories

**Propósito.** Esta etapa existe para que unknown categories sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **feature availability**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Feature names

**Propósito.** Esta etapa existe para que feature names sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **nulos después de transform**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Serialización

**Propósito.** Esta etapa existe para que serialización sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dimensión**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| nulos después de transform | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar clasificar columnas; comparar con baseline y registrar la causa |

| dimensión | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar contratos; comparar con baseline y registrar la causa |

| categorías desconocidas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pipeline; comparar con baseline y registrar la causa |

| drift de escala | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar fit solo train; comparar con baseline y registrar la causa |

| feature availability | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar unknown categories; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,742 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, Pipeline, ColumnTransformer. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Pipeline: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Imputación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Escalamiento: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Codificación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cardinalidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Features temporales: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **target encoding out-of-fold:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **feature hashing:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **splines:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **interaction constraints:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **feature stores:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
