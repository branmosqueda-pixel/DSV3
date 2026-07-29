# Casos resueltos y derivaciones — Visión por computadora con CNN

## Caso 1. Resolución guiada del problema central

**Contexto:** Imágenes sintéticas de botellas se clasifican por defecto.

**Pregunta:** ¿Cómo aprender patrones espaciales y evaluar defectos sin fuga entre imágenes relacionadas?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** ImageFolder carga train/val, una CNN pequeña aprende filtros y se calcula accuracy. El modelo se guarda con mapa de clases.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Imagen tensor, Convolución, Receptive field. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con ResNet. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Convolución discreta simplificada.

$$
y_{i,j,k}=\sum_{u,v,c}w_{u,v,c,k}x_{i+u,j+v,c}+b_k
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Inspecciona clases e imágenes, verifica dimensiones, balance y posibles artefactos de generación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea Dataset/ImageFolder y transformaciones separadas para train y evaluación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Entrena una CNN pequeña y reporta matriz de confusión y ejemplos mal clasificados.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Aplica augmentaciones plausibles de iluminación/rotación y prueba cuáles cambian etiqueta.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Realiza transfer learning con un modelo liviano, congelando y descongelando etapas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Evalúa robustez por iluminación y crea un criterio de rechazo para baja confianza.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Imagen tensor aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Convolución aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Receptive field aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Pooling aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Augmentation aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Split por origen aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Métricas aunque la métrica global fuera buena?
