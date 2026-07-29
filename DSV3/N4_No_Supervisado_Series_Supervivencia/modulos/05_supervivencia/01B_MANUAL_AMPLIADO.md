# Manual ampliado V3 — Análisis de supervivencia y modelos Cox

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Origen y evento

**Propósito.** Esta etapa existe para que origen y evento sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas y at-risk table**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Censura

**Propósito.** Esta etapa existe para que censura sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **censura por grupo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Km

**Propósito.** Esta etapa existe para que KM sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **Schoenfeld**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Comparación de grupos

**Propósito.** Esta etapa existe para que comparación de grupos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **concordance**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Cox

**Propósito.** Esta etapa existe para que Cox sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residuales martingala**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Hr e intervalos

**Propósito.** Esta etapa existe para que HR e intervalos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **calibración temporal**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Ph

**Propósito.** Esta etapa existe para que PH sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **curvas y at-risk table**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Perfiles y política

**Propósito.** Esta etapa existe para que perfiles y política sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **censura por grupo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| curvas y at-risk table | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar origen y evento; comparar con baseline y registrar la causa |

| censura por grupo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar censura; comparar con baseline y registrar la causa |

| Schoenfeld | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar KM; comparar con baseline y registrar la causa |

| concordance | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar comparación de grupos; comparar con baseline y registrar la causa |

| residuales martingala | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar Cox; comparar con baseline y registrar la causa |

| calibración temporal | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar HR e intervalos; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,375 caracteres de código ejecutable. Los métodos visibles son: KaplanMeierFitter, CoxPHFitter. Los archivos producidos incluyen: cox_hazard_ratios.csv, cox_profiles.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Duración: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Censura derecha: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Función de supervivencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Hazard: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Kaplan–Meier: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Log-rank: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cox PH: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Proporcionalidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Predicción temporal: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **time-varying covariates:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **competing risks:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **AFT:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **left truncation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **recurrent events:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
