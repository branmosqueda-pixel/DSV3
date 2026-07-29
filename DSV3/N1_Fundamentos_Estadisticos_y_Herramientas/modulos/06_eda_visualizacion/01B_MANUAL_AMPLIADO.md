# Manual ampliado V3 — Análisis exploratorio y visualización

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Pregunta y unidad

**Propósito.** Esta etapa existe para que pregunta y unidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **ejes truncados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Perfil univariado

**Propósito.** Esta etapa existe para que perfil univariado sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **agregaciones inconsistentes**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Relaciones

**Propósito.** Esta etapa existe para que relaciones sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **categorías con pocos casos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Segmentos

**Propósito.** Esta etapa existe para que segmentos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **missingness por segmento**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Tiempo

**Propósito.** Esta etapa existe para que tiempo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar media y mediana**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Anomalías

**Propósito.** Esta etapa existe para que anomalías sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **ejes truncados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Síntesis y siguientes pruebas

**Propósito.** Esta etapa existe para que síntesis y siguientes pruebas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **agregaciones inconsistentes**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué estructura, anomalías y segmentos existen antes de modelar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| ejes truncados | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pregunta y unidad; comparar con baseline y registrar la causa |

| agregaciones inconsistentes | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar perfil univariado; comparar con baseline y registrar la causa |

| categorías con pocos casos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar relaciones; comparar con baseline y registrar la causa |

| missingness por segmento | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar segmentos; comparar con baseline y registrar la causa |

| comparar media y mediana | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tiempo; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,524 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: eda_daily_sales.png, eda_summary.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Distribución: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Segmentación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Temporalidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Valores extremos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Gramática visual: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica EDA y confirmación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **ECDF:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **visualización de incertidumbre:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **small multiples:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Simpson:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **diseño accesible:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
