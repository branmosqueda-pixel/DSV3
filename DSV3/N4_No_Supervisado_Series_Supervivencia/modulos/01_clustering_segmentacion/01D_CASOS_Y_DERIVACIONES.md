# Casos resueltos y derivaciones — Clustering y segmentación

## Caso 1. Resolución guiada del problema central

**Contexto:** Clientes se representan por recencia, frecuencia y gasto para diseñar estrategias diferenciadas.

**Pregunta:** ¿Cómo descubrir grupos útiles sin etiquetas y evitar tratar cualquier partición como verdad?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** RFM se transforma con log1p y StandardScaler. Se comparan k=2…8 y se perfilan medianas originales del k elegido.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Representación, K-Means, Inicialización. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con GMM. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Objetivo K-Means.

$$
\min_{C_1,\ldots,C_K}\sum_{k=1}^{K}\sum_{x_i\in C_k}\lVert x_i-\mu_k\rVert^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Silhouette individual.

$$
s(i)=\frac{b(i)-a(i)}{\max(a(i),b(i))}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Construye RFM por cliente con fecha de corte explícita y trata clientes sin actividad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Escala variables y compara KMeans para varios k usando silhouette y tamaño mínimo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Perfila segmentos con variables no usadas en clustering y asigna nombres descriptivos después del análisis.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Mide estabilidad con re-muestreo/semillas y matriz de concordancia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Propón una acción diferenciada por segmento y una métrica de evaluación futura.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Compara contra una segmentación por reglas simples y decide si el clustering agrega valor.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Representación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de K-Means aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Inicialización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Silhouette aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Perfilado aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estabilidad aunque la métrica global fuera buena?
