# Manual ampliado V3 — APIs de inferencia con FastAPI y Docker

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un modelo de default debe responder online sin cargarse en cada solicitud. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Serializar pipeline

**Propósito.** Esta etapa existe para que serializar pipeline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **model load count**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Schema

**Propósito.** Esta etapa existe para que schema sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **invalid payload**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Lifespan

**Propósito.** Esta etapa existe para que lifespan sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **missing artifact**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Endpoints

**Propósito.** Esta etapa existe para que endpoints sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **concurrent requests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Middleware

**Propósito.** Esta etapa existe para que middleware sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **large batch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Tests

**Propósito.** Esta etapa existe para que tests sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **timeout**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Dockerfile

**Propósito.** Esta etapa existe para que Dockerfile sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **container scan**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Benchmark

**Propósito.** Esta etapa existe para que benchmark sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **model load count**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Security

**Propósito.** Esta etapa existe para que security sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **invalid payload**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| model load count | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar serializar pipeline; comparar con baseline y registrar la causa |

| invalid payload | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar schema; comparar con baseline y registrar la causa |

| missing artifact | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar lifespan; comparar con baseline y registrar la causa |

| concurrent requests | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar endpoints; comparar con baseline y registrar la causa |

| large batch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar middleware; comparar con baseline y registrar la causa |

| timeout | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tests; comparar con baseline y registrar la causa |

| container scan | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar Dockerfile; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 4,101 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, FastAPI, TestClient, Dockerfile. Los archivos producidos incluyen: fastapi_solution. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Contrato HTTP: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Pydantic: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Lifespan: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Health vs readiness: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Idempotencia y request ID: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Docker image: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Latencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Fallos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **async I/O:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **batching:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **gRPC:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Kubernetes probes:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **canary deployment:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **auth and rate limiting:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
