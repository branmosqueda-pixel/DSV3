# Casos resueltos y derivaciones — Ingeniería de software para Data Science

## Caso 1. Resolución guiada del problema central

**Contexto:** Una métrica usada en producción necesita paquete, contratos, tests y CI.

**Pregunta:** ¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** El notebook crea un paquete sales_pkg, función weighted_average con validaciones y prueba pytest que se ejecuta en subprocess.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Arquitectura por capas, API interna, Testing pyramid. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con hexagonal architecture. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Identifica lógica, estado global y dependencias ocultas del notebook original.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Diseña estructura `src/`, configuración y CLI con interfaces claras.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Implementa funciones puras para carga, validación, features, predicción y reporte.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Añade pruebas unitarias, integración y un golden test con tolerancias.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Configura ruff/mypy/pre-commit y corrige hallazgos relevantes.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Construye paquete editable y demuestra ejecución desde terminal limpia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Arquitectura por capas aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de API interna aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Testing pyramid aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Lint y formato aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Type checking aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Observabilidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Dependency inversion aunque la métrica global fuera buena?
