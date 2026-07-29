# Casos resueltos y derivaciones — Liderazgo técnico y ejecución de equipos

## Caso 1. Resolución guiada del problema central

**Contexto:** Hay cuatro iniciativas, deuda técnica y un incidente por cambio de esquema.

**Pregunta:** ¿Cómo elevar la calidad de decisiones del equipo, no solo producir código individual?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se ordenan iniciativas con score, se evalúa una propuesta con rúbrica y se genera postmortem con impacto, timeline, causa y acciones.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Prioritización, RFC, Code review. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con org design. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Heurística; se complementa con riesgo y dependencias.

$$
prioridad\approx\frac{impacto\times alcance\times confianza}{esfuerzo}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Revisa un PR y clasifica comentarios en bloqueante, importante y sugerencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Define estándar mínimo de repositorio, pruebas, datos, modelos y documentación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Redacta RFC con contexto, opciones, decisión, trade-offs, rollout y métricas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Conduce un postmortem sin culpa: línea temporal, factores contribuyentes y acciones sistémicas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Diseña plan de mentoría de ocho semanas con resultados observables.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Simula desacuerdo técnico y escribe cómo resolverlo mediante experimento o criterio de decisión.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Prioritización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de RFC aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Code review aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Delegación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Mentoría aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Incident response aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Blameless postmortem aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Technical strategy aunque la métrica global fuera buena?
