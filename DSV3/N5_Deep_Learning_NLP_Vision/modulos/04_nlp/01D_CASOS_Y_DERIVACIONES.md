# Casos resueltos y derivaciones — Procesamiento de lenguaje natural

## Caso 1. Resolución guiada del problema central

**Contexto:** Reseñas de productos se clasifican por sentimiento.

**Pregunta:** ¿Cómo representar texto y evaluar modelos sin aprender atajos de formato o fuente?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** TF-IDF de uni/bigramas alimenta regresión logística. Se imprime reporte y términos de mayor coeficiente por clase.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Tokenización, TF-IDF, Sparsity. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con transformers. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Ponderación TF-IDF.

$$
tfidf(t,d)=tf(t,d)\log\frac{N}{df(t)}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Evalúa el dominio: argumentos positivos, probabilidades distintas de cero y comportamiento cerca de los límites.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Limpia texto mínimamente sin borrar negaciones o acentos útiles y crea split estratificado.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Entrena baseline TF-IDF + logística y analiza términos de mayor peso.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Construye vocabulario, Dataset y una red simple para texto.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Reporta F1 por clase, matriz de confusión y ejemplos ambiguos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Prueba sensibilidad a mayúsculas, errores ortográficos y frases bilingües.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Audita términos sensibles y documenta riesgos de automatizar decisiones desde texto.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Tokenización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de TF-IDF aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Sparsity aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Preprocesamiento aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Split aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Evaluación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Interpretación aunque la métrica global fuera buena?
