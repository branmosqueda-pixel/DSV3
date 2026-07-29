# Manual ampliado V3 — Probabilidad y simulación

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir mecanismo

**Propósito.** Esta etapa existe para que definir mecanismo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **semillas múltiples**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Elegir distribución

**Propósito.** Esta etapa existe para que elegir distribución sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **convergencia por repeticiones**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Fijar semilla

**Propósito.** Esta etapa existe para que fijar semilla sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **validar soporte**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Simular

**Propósito.** Esta etapa existe para que simular sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar frecuencias con probabilidades**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Comparar con resultado analítico

**Propósito.** Esta etapa existe para que comparar con resultado analítico sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **revisar independencia**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Hacer sensibilidad

**Propósito.** Esta etapa existe para que hacer sensibilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **semillas múltiples**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| semillas múltiples | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir mecanismo; comparar con baseline y registrar la causa |

| convergencia por repeticiones | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar elegir distribución; comparar con baseline y registrar la causa |

| validar soporte | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar fijar semilla; comparar con baseline y registrar la causa |

| comparar frecuencias con probabilidades | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar simular; comparar con baseline y registrar la causa |

| revisar independencia | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar comparar con resultado analítico; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,296 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Espacio muestral: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Probabilidad condicional: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Independencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Variables aleatorias: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Monte Carlo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Ley de los grandes números: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **Markov:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Monte Carlo variance reduction:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Bayes:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **procesos de Poisson:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **copulas:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
