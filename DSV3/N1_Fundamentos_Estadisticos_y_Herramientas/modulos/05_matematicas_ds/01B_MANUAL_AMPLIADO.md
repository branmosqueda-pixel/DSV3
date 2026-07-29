# Manual ampliado V3 — Matemáticas esenciales para Data Science

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Representar datos como arreglos

**Propósito.** Esta etapa existe para que representar datos como arreglos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **shape mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Comprobar dimensiones

**Propósito.** Esta etapa existe para que comprobar dimensiones sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gradiente numérico frente a analítico**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Derivar pérdida

**Propósito.** Esta etapa existe para que derivar pérdida sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curva de pérdida**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Implementar gradiente

**Propósito.** Esta etapa existe para que implementar gradiente sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **número de condición**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Comparar con solución cerrada

**Propósito.** Esta etapa existe para que comparar con solución cerrada sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **efecto de escalamiento**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Analizar sensibilidad

**Propósito.** Esta etapa existe para que analizar sensibilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **shape mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué significan geométricamente los modelos y cómo se optimizan?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| shape mismatch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar representar datos como arreglos; comparar con baseline y registrar la causa |

| gradiente numérico frente a analítico | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar comprobar dimensiones; comparar con baseline y registrar la causa |

| curva de pérdida | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar derivar pérdida; comparar con baseline y registrar la causa |

| número de condición | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar implementar gradiente; comparar con baseline y registrar la causa |

| efecto de escalamiento | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar comparar con solución cerrada; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,320 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Vectores: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Matrices: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Derivada y gradiente: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Optimización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Condicionamiento: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Probabilidad como medida: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **autovalores:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **SVD:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **convexidad:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **regularización L1/L2:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **optimización estocástica:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
