# Casos resueltos y derivaciones — Clasificación y decisiones por umbral

## Caso 1. Resolución guiada del problema central

**Contexto:** El default es poco frecuente y el costo de omitir uno es diez veces mayor que revisar un caso sano.

**Pregunta:** ¿Cómo transformar probabilidades en acciones considerando prevalencia y costos?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Una regresión logística produce probabilidades. Se calcula ROC, PR y Brier; después se recorre el umbral minimizando 10·FN + FP.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Score y probabilidad, ROC AUC, PR AUC. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con cost-sensitive learning. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Pureza de alertas.

$$
Precision=\frac{TP}{TP+FP}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Cobertura de positivos.

$$
Recall=\frac{TP}{TP+FN}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Calidad probabilística.

$$
Brier=\frac{1}{n}\sum_i(p_i-y_i)^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define clase positiva, prevalencia, momento de scoring y acción asociada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Entrena DummyClassifier, logística y árbol/ensemble con pipeline.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Reporta matriz de confusión, ROC-AUC, PR-AUC, precision, recall y calibración.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Construye una matriz monetaria de FP/FN y elige umbral que minimiza costo bajo capacidad limitada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Compara Platt e isotonic calibration sin tocar test durante selección.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Segmenta errores por región, propósito y rangos de ingreso para detectar inestabilidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Score y probabilidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de ROC AUC aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de PR AUC aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Matriz de confusión aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Calibración aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Umbral aunque la métrica global fuera buena?
