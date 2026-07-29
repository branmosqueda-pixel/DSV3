# Pistas progresivas — Entorno, terminal, Git y reproducibilidad

Usa una pista por vez. Escribe qué intentaste antes de abrir la siguiente.

## Ejercicio 1

Construye una tabla con columnas: concepto, definición, entrada, salida, supuesto, ejemplo y contraejemplo.

## Ejercicio 2

Empieza por la unidad de observación. Una validación debe poder expresarse como una condición booleana o una prueba.

## Ejercicio 3

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Ejecuta `python --version`, `where python` y `conda info --envs`; registra qué intérprete está activo y explica cómo comprobarías que VS Code usa el mismo.

## Ejercicio 4

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Crea `practica_modulo_01/` con `data/`, `src/`, `tests/`, `reports/` y `README.md`. Copia únicamente una muestra de 500 filas a `data/` y conserva el dataset original fuera del repositorio de práctica.

## Ejercicio 5

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Escribe `src/sales_summary.py` con `pathlib` para leer la muestra y producir `reports/summary.csv` con filas, columnas, ventas netas totales y transacciones únicas.

## Ejercicio 6

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Crea una prueba `tests/test_sales_summary.py` que compruebe que el resultado tiene una fila, ventas no negativas y transacciones únicas menores o iguales a filas.

## Ejercicio 7

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Inicializa Git y realiza al menos cinco commits lógicos: estructura, script, prueba, documentación y corrección. Crea una rama `fix/relative-paths`, cambia una ruta absoluta por relativa y fusiona la rama.

## Ejercicio 8

Primera pista: divide la tarea en entrada, transformación, verificación y salida. Conceptos relevantes: entornos, rutas, terminal, commits, ramas, reproducibilidad.

Segunda pista: Exporta `environment.yml` o un archivo mínimo de dependencias, calcula SHA-256 del dato y documenta un comando único para recrear el reporte desde cero.

## Síntesis

No elijas el método por la métrica más alta sin considerar estabilidad, costo, disponibilidad de variables y posibilidad de acción.
