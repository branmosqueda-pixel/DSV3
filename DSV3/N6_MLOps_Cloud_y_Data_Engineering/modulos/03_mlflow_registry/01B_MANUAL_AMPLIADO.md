# Manual ampliado V3 — MLflow, tracking y registro de modelos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un bosque se entrena varias veces y se necesita identificar el artefacto que produjo la mejor evaluación. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Tracking store

**Propósito.** Esta etapa existe para que tracking store sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **missing artifact**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Experiment

**Propósito.** Esta etapa existe para que experiment sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **same run reused**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Start_run

**Propósito.** Esta etapa existe para que start_run sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **unversioned data**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Log params/metrics

**Propósito.** Esta etapa existe para que log params/metrics sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **metric mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Log model/signature

**Propósito.** Esta etapa existe para que log model/signature sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **permissions**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Compare

**Propósito.** Esta etapa existe para que compare sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **missing artifact**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Register

**Propósito.** Esta etapa existe para que register sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **same run reused**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Approve

**Propósito.** Esta etapa existe para que approve sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **unversioned data**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| missing artifact | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tracking store; comparar con baseline y registrar la causa |

| same run reused | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar experiment; comparar con baseline y registrar la causa |

| unversioned data | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar start_run; comparar con baseline y registrar la causa |

| metric mismatch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar log params/metrics; comparar con baseline y registrar la causa |

| permissions | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar log model/signature; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,772 caracteres de código ejecutable. Los métodos visibles son: RandomForestClassifier. Los archivos producidos incluyen: mlruns. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Run: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Tracking URI: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Artifact: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Signature: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Registry: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Lineage: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Promotion gates: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **remote backend:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **model aliases:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **MLflow Projects:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **evaluation API:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **deployment integrations:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
