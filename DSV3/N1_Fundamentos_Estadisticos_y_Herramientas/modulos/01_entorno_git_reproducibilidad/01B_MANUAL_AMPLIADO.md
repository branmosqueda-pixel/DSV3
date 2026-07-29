# Manual ampliado V3 — Entorno, terminal, Git y reproducibilidad

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Detectar la raíz buscando archivos marcadores

**Propósito.** Esta etapa existe para que detectar la raíz buscando archivos marcadores sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cambiar la carpeta raíz y comprobar que el script sigue funcionando**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Usar pathlib para entradas y salidas

**Propósito.** Esta etapa existe para que usar pathlib para entradas y salidas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **eliminar una dependencia para verificar que la instalación documentada la restaura**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Capturar versiones y parámetros

**Propósito.** Esta etapa existe para que capturar versiones y parámetros sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **modificar una fila del CSV y confirmar que cambia el hash**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Crear pruebas de humo y de contrato

**Propósito.** Esta etapa existe para que crear pruebas de humo y de contrato sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **clonar en otra carpeta y ejecutar solo con el README**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Inicializar git y hacer commits pequeños

**Propósito.** Esta etapa existe para que inicializar Git y hacer commits pequeños sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cambiar la carpeta raíz y comprobar que el script sigue funcionando**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Reproducir desde una terminal nueva

**Propósito.** Esta etapa existe para que reproducir desde una terminal nueva sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **eliminar una dependencia para verificar que la instalación documentada la restaura**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| cambiar la carpeta raíz y comprobar que el script sigue funcionando | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar detectar la raíz buscando archivos marcadores; comparar con baseline y registrar la causa |

| eliminar una dependencia para verificar que la instalación documentada la restaura | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar usar pathlib para entradas y salidas; comparar con baseline y registrar la causa |

| modificar una fila del CSV y confirmar que cambia el hash | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar capturar versiones y parámetros; comparar con baseline y registrar la causa |

| clonar en otra carpeta y ejecutar solo con el README | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar crear pruebas de humo y de contrato; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,675 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: environment_manifest.json, reproducible_summary.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Entorno de ejecución: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Proyecto: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Ejecución: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Rutas portables: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Git y commit: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Hash y manifiesto: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **locks de dependencias:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **contenedores:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **data versioning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **semillas y determinismo parcial:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **provenance de artefactos:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
