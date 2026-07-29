# Manual ampliado V3 — Validación, métricas y estabilidad

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un solo split produce una cifra atractiva, pero folds y semillas muestran variación. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Estrategia según unidad

**Propósito.** Esta etapa existe para que estrategia según unidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **fold composition**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Métricas predefinidas

**Propósito.** Esta etapa existe para que métricas predefinidas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **leakage por grupos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Cv

**Propósito.** Esta etapa existe para que CV sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **learning curves**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Variabilidad

**Propósito.** Esta etapa existe para que variabilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **semillas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Subgrupos

**Propósito.** Esta etapa existe para que subgrupos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **test de otro periodo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Test final una vez

**Propósito.** Esta etapa existe para que test final una vez sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **fold composition**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| fold composition | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar estrategia según unidad; comparar con baseline y registrar la causa |

| leakage por grupos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas predefinidas; comparar con baseline y registrar la causa |

| learning curves | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar CV; comparar con baseline y registrar la causa |

| semillas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar variabilidad; comparar con baseline y registrar la causa |

| test de otro periodo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar subgrupos; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,390 caracteres de código ejecutable. Los métodos visibles son: RandomForestClassifier. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Cross-validation: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estratificación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica GroupKFold: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Time split: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Generalization gap: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Incertidumbre de métrica: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **nested CV:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **bootstrap de desempeño:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **prequential evaluation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **conformal risk control:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **benchmark uncertainty:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
