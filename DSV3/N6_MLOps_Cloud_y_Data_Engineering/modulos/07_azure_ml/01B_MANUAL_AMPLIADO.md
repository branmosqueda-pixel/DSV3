# Manual ampliado V3 — Azure Machine Learning y operación cloud

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: El entrenamiento se define como command job y el modelo se publicará en managed online endpoint. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Workspace

**Propósito.** Esta etapa existe para que workspace sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **credential scope**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Assets

**Propósito.** Esta etapa existe para que assets sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **region quotas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Environment

**Propósito.** Esta etapa existe para que environment sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **environment build**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Compute

**Propósito.** Esta etapa existe para que compute sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **data permissions**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Job

**Propósito.** Esta etapa existe para que job sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **endpoint logs**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Mlflow

**Propósito.** Esta etapa existe para que MLflow sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cost**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Register

**Propósito.** Esta etapa existe para que register sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **credential scope**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Endpoint

**Propósito.** Esta etapa existe para que endpoint sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **region quotas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Monitor/cost

**Propósito.** Esta etapa existe para que monitor/cost sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **environment build**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| credential scope | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar workspace; comparar con baseline y registrar la causa |

| region quotas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar assets; comparar con baseline y registrar la causa |

| environment build | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar environment; comparar con baseline y registrar la causa |

| data permissions | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar compute; comparar con baseline y registrar la causa |

| endpoint logs | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar job; comparar con baseline y registrar la causa |

| cost | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar MLflow; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,915 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: azure_ml_specs. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Workspace: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Data asset: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Environment: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Compute: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Command job: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Managed endpoint: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Identity y RBAC: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cost governance: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **pipelines:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **responsible AI dashboard:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **batch endpoints:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **private networking:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **IaC:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
