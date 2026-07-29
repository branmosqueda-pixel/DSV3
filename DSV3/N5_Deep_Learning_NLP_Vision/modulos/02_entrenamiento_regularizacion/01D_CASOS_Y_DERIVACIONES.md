# Casos resueltos y derivaciones — Entrenamiento, regularización y diagnóstico de redes

## Caso 1. Resolución guiada del problema central

**Contexto:** Una MLP para regresión usa dropout, AdamW y early stopping.

**Pregunta:** ¿Cómo entrenar una red sin confundir menor pérdida de train con mejor generalización?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Una MLP de 32 unidades se entrena hasta que validación no mejora 20 épocas. Se guarda best_state y el escalador.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Mini-batch, Optimización, Learning rate. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con LR finder. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Regularización L2 conceptual.

$$
L_{total}=L_{data}+\lambda\lVert w\rVert_2^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Momento de Adam.

$$
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Crea baseline logístico y MLP tabular con partición fija.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Implementa bucle de entrenamiento con `model.train()`, `model.eval()` y no-grad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Compara dropout, weight decay, batch normalization y early stopping mediante ablaciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Grafica curvas y diagnostica underfitting/overfitting.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Ajusta threshold y calibración fuera del bucle de entrenamiento.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Justifica arquitectura por datos y costo, no por profundidad arbitraria.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Mini-batch aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Optimización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Learning rate aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Dropout aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Weight decay aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Early stopping aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Batch normalization aunque la métrica global fuera buena?
