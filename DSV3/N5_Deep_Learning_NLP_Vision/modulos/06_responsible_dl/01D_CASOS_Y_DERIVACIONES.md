# Casos resueltos y derivaciones — Deep Learning responsable

## Caso 1. Resolución guiada del problema central

**Contexto:** Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones.

**Pregunta:** ¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se calcula AUC, TPR y FPR por región, Brier global y cambio de probabilidad ante ruido numérico.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Intended use, Subgroup performance, Fairness criteria. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con differential privacy. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Recall por grupo.

$$
TPR_g=P(\hat Y=1\mid Y=1,G=g)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Falsos positivos por grupo.

$$
FPR_g=P(\hat Y=1\mid Y=0,G=g)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define uso previsto, usuarios, sujetos afectados y daño de errores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Evalúa desempeño por clase, iluminación y perturbación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Prueba ruido, blur, cambio de brillo y entradas fuera de distribución.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Genera explicaciones visuales o de atribución y verifica si se enfocan en el objeto relevante.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Define umbral de abstención y escalamiento humano.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Completa una model card con límites, monitoreo y condiciones de retirada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Intended use aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Subgroup performance aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Fairness criteria aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Robustez aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Explicabilidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Privacy aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Human oversight aunque la métrica global fuera buena?
