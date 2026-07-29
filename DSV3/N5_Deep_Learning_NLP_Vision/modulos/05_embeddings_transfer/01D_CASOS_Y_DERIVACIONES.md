# Casos resueltos y derivaciones — Embeddings y aprendizaje por transferencia

## Caso 1. Resolución guiada del problema central

**Contexto:** Un extractor visual se preentrena en clases de defecto y se adapta a tarea binaria con pocos parámetros.

**Pregunta:** ¿Cómo reutilizar una representación aprendida y saber si realmente transfiere?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se preentrena CNN multiclase, congela extractor y entrena cabeza binaria. Se obtienen embeddings de 32 dimensiones y norma media.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Embedding, Feature extractor, Congelamiento. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con contrastive learning. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Extractor y cabeza.

$$
z=f_\theta(x),\quad \hat y=g_\phi(z)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Similitud en embedding.

$$
cos(z_i,z_j)=\frac{z_i^Tz_j}{\lVert z_i\rVert\lVert z_j\rVert}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Obtén embeddings de tickets y normalízalos para similitud coseno.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Construye búsqueda top-k y un conjunto manual de 30 consultas con relevancia esperada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Evalúa recall@k y latencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Agrupa embeddings y compara temas con etiquetas existentes sin usarlas para entrenar.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Compara modelo multilingüe y baseline TF-IDF.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña actualización, versionado e índice local que funcione offline una vez descargado el modelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Embedding aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Feature extractor aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Congelamiento aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Fine-tuning aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Domain shift aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Evaluación de representación aunque la métrica global fuera buena?
