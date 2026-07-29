# Casos resueltos y derivaciones — Comunicación de incertidumbre y decisión

## Caso 1. Resolución guiada del problema central

**Contexto:** El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.

**Pregunta:** ¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Una distribución bootstrap del efecto B-A se resume con media, intervalo y probabilidad de efecto positivo. La recomendación cambia si el límite inferior supera el costo mínimo relevante.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Estimación puntual, Intervalo, Distribución predictiva. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con value of information. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Una decisión óptima minimiza pérdida esperada, no necesariamente maximiza una métrica técnica.

$$
a^*=\arg\min_a E[L(a,\theta)\mid datos]
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Convierte el resultado del A/B test en tres escenarios: conservador, central y favorable.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea un gráfico de efecto con intervalo y una tabla de impacto monetario por escenario.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Redacta una recomendación ejecutiva de máximo 250 palabras que distinga evidencia, supuestos y decisión.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Identifica cinco frases engañosas, como “95% seguro”, y reescríbelas correctamente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Diseña un dashboard con métrica primaria, guardrails, tamaño de muestra y fecha de madurez.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Responde objeciones: “el p-value es 0.06”, “la variante ganó en una región” y “dupliquemos la muestra hasta que sea significativa”.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Estimación puntual aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Intervalo aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Distribución predictiva aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Calibración verbal aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Decisión bajo pérdida aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Visualización honesta aunque la métrica global fuera buena?
