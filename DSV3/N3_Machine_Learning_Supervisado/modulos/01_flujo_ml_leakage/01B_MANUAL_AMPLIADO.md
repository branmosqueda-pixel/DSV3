# Manual ampliado V3 — Flujo de Machine Learning y prevención de leakage

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir prediction time

**Propósito.** Esta etapa existe para que definir prediction time sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **feature availability table**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Inventario de features

**Propósito.** Esta etapa existe para que inventario de features sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **permutation de fechas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Lista de variables prohibidas

**Propósito.** Esta etapa existe para que lista de variables prohibidas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **drop strongest feature**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Split

**Propósito.** Esta etapa existe para que split sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **group split**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Pipeline

**Propósito.** Esta etapa existe para que pipeline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **auditar transformaciones**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Baseline

**Propósito.** Esta etapa existe para que baseline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **feature availability table**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Test final congelado

**Propósito.** Esta etapa existe para que test final congelado sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **permutation de fechas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| feature availability table | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir prediction time; comparar con baseline y registrar la causa |

| permutation de fechas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar inventario de features; comparar con baseline y registrar la causa |

| drop strongest feature | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar lista de variables prohibidas; comparar con baseline y registrar la causa |

| group split | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar split; comparar con baseline y registrar la causa |

| auditar transformaciones | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pipeline; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,119 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, Pipeline, ColumnTransformer. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Target y horizonte: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Ventana de observación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Leakage de target: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Leakage de partición: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Split compatible: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Baseline: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **point-in-time joins:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **feature stores:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **label delay:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **backfills:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **training-serving skew:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
