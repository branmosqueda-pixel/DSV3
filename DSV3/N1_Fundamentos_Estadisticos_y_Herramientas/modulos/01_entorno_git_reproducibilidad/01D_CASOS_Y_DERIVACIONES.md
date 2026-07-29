# Casos resueltos y derivaciones — Entorno, terminal, Git y reproducibilidad

## Caso 1. Resolución guiada del problema central

**Contexto:** Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.

**Pregunta:** ¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se calcula un resumen de transacciones y se guarda junto con un manifiesto de Python, pandas y SHA-256 del CSV. Al repetir el proceso, los mismos datos y código deben producir el mismo resumen; si el hash cambia, la comparación deja de ser válida.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Entorno de ejecución, Proyecto, Ejecución. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con locks de dependencias. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### El hash cambia si cambia un solo byte; no garantiza que los datos sean correctos, pero sí permite detectar que no son los mismos.

$$
h=\operatorname{SHA256}(bytes)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Entorno de ejecución aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Proyecto aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Ejecución aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Rutas portables aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Git y commit aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Hash y manifiesto aunque la métrica global fuera buena?
