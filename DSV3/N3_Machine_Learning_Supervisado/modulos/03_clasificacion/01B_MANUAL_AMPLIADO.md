# Manual ampliado V3 — Clasificación y decisiones por umbral

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: El default es poco frecuente y el costo de omitir uno es diez veces mayor que revisar un caso sano. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir positivo

**Propósito.** Esta etapa existe para que definir positivo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas PR**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Baseline

**Propósito.** Esta etapa existe para que baseline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **reliability plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Probabilidades

**Propósito.** Esta etapa existe para que probabilidades sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **prevalencia por periodo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Discriminación

**Propósito.** Esta etapa existe para que discriminación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **confusión por grupo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Calibración

**Propósito.** Esta etapa existe para que calibración sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **capacity constraint**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Umbral por costo

**Propósito.** Esta etapa existe para que umbral por costo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas PR**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Segmentos

**Propósito.** Esta etapa existe para que segmentos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **reliability plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| curvas PR | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir positivo; comparar con baseline y registrar la causa |

| reliability plot | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline; comparar con baseline y registrar la causa |

| prevalencia por periodo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar probabilidades; comparar con baseline y registrar la causa |

| confusión por grupo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar discriminación; comparar con baseline y registrar la causa |

| capacity constraint | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar calibración; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,998 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, Pipeline, ColumnTransformer. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Score y probabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica ROC AUC: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica PR AUC: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Matriz de confusión: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Calibración: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Umbral: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **cost-sensitive learning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **reject option:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **calibration methods:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **decision curves:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **selective classification:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
