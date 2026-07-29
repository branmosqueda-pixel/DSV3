# Manual ampliado V3 — Clustering y segmentación

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Unidad cliente

**Propósito.** Esta etapa existe para que unidad cliente sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **escala**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Features accionables

**Propósito.** Esta etapa existe para que features accionables sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **outliers**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Transformación

**Propósito.** Esta etapa existe para que transformación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cluster size**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Varios k

**Propósito.** Esta etapa existe para que varios k sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **silhouette por punto**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Estabilidad

**Propósito.** Esta etapa existe para que estabilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **stability ARI**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Perfilado

**Propósito.** Esta etapa existe para que perfilado sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **drift temporal**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Prueba de intervención

**Propósito.** Esta etapa existe para que prueba de intervención sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **escala**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| escala | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar unidad cliente; comparar con baseline y registrar la causa |

| outliers | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar features accionables; comparar con baseline y registrar la causa |

| cluster size | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar transformación; comparar con baseline y registrar la causa |

| silhouette por punto | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar varios k; comparar con baseline y registrar la causa |

| stability ARI | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar estabilidad; comparar con baseline y registrar la causa |

| drift temporal | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar perfilado; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,564 caracteres de código ejecutable. Los métodos visibles son: KMeans. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Representación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica K-Means: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Inicialización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Silhouette: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Perfilado: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **GMM:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **HDBSCAN:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **spectral:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **mixed data:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **uplift by segment:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
