# Manual ampliado V3 — Muestreo, estimadores e intervalos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir población

**Propósito.** Esta etapa existe para que definir población sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar composición muestra/población**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Identificar marco

**Propósito.** Esta etapa existe para que identificar marco sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **effective sample size**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Elegir diseño

**Propósito.** Esta etapa existe para que elegir diseño sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cluster robust SE**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Calcular pesos si aplica

**Propósito.** Esta etapa existe para que calcular pesos si aplica sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **bootstrap por unidad correcta**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Estimar

**Propósito.** Esta etapa existe para que estimar sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sensibilidad a pesos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Cuantificar error

**Propósito.** Esta etapa existe para que cuantificar error sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar composición muestra/población**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Documentar no respuesta

**Propósito.** Esta etapa existe para que documentar no respuesta sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **effective sample size**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| comparar composición muestra/población | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir población; comparar con baseline y registrar la causa |

| effective sample size | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar identificar marco; comparar con baseline y registrar la causa |

| cluster robust SE | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar elegir diseño; comparar con baseline y registrar la causa |

| bootstrap por unidad correcta | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar calcular pesos si aplica; comparar con baseline y registrar la causa |

| sensibilidad a pesos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar estimar; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,704 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Población objetivo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Diseño de muestreo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estimador: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Error estándar: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Intervalo de confianza: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Bootstrap: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **Horvitz-Thompson:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **finite population correction:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **survey calibration:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **bootstrap por clusters:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **missing not at random:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
