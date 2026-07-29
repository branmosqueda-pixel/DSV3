# Manual ampliado V3 — Monitoreo de datos, modelos y decisiones

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: La distribución de solicitudes de crédito cambia respecto al entrenamiento. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Baseline

**Propósito.** Esta etapa existe para que baseline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **seasonality false alarm**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Quality

**Propósito.** Esta etapa existe para que quality sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **small samples**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Service metrics

**Propósito.** Esta etapa existe para que service metrics sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **bin sensitivity**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Drift

**Propósito.** Esta etapa existe para que drift sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **label delay**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Labels

**Propósito.** Esta etapa existe para que labels sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **segment drift**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Performance

**Propósito.** Esta etapa existe para que performance sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **alert fatigue**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Alerts

**Propósito.** Esta etapa existe para que alerts sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **seasonality false alarm**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Runbook

**Propósito.** Esta etapa existe para que runbook sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **small samples**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Retraining

**Propósito.** Esta etapa existe para que retraining sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **bin sensitivity**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo detectar degradación y asociar cada alerta con una acción?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| seasonality false alarm | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline; comparar con baseline y registrar la causa |

| small samples | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar quality; comparar con baseline y registrar la causa |

| bin sensitivity | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar service metrics; comparar con baseline y registrar la causa |

| label delay | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar drift; comparar con baseline y registrar la causa |

| segment drift | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar labels; comparar con baseline y registrar la causa |

| alert fatigue | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar performance; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,689 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: drift_report.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Service monitoring: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Data quality: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Data drift: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Concept drift: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Performance monitoring: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica PSI: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Alert design: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Retraining: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **Evidently:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **online monitoring:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **change detection:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **shadow labels:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **causal monitoring:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
