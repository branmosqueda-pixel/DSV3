# Manual ampliado V3 — Diseño de sistemas de Machine Learning

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una API debe procesar 40 RPS con p95 menor a 150 ms y tolerar fallas de features o modelo. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Requirements

**Propósito.** Esta etapa existe para que requirements sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **load test**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Estimando y policy

**Propósito.** Esta etapa existe para que estimando y policy sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dependency chaos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Data flow

**Propósito.** Esta etapa existe para que data flow sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **stale features**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Components

**Propósito.** Esta etapa existe para que components sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **schema change**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Capacity

**Propósito.** Esta etapa existe para que capacity sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **fallback quality**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Failure modes

**Propósito.** Esta etapa existe para que failure modes sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cost model**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Security

**Propósito.** Esta etapa existe para que security sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **load test**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Deployment

**Propósito.** Esta etapa existe para que deployment sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dependency chaos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Monitoring

**Propósito.** Esta etapa existe para que monitoring sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **stale features**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| load test | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar requirements; comparar con baseline y registrar la causa |

| dependency chaos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar estimando y policy; comparar con baseline y registrar la causa |

| stale features | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar data flow; comparar con baseline y registrar la causa |

| schema change | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar components; comparar con baseline y registrar la causa |

| fallback quality | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar capacity; comparar con baseline y registrar la causa |

| cost model | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar failure modes; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,970 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: ml_system_architecture.mmd, ml_system_fmea.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Requirements: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Batch vs online: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Feature architecture: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Serving: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Decision layer: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Reliability: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Capacity: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica FMEA: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Observability: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **streaming:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **feature stores:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Kubernetes:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **multi-model serving:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **edge ML:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **event-driven systems:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
