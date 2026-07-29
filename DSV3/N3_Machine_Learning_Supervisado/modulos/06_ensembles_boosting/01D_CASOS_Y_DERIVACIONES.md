# Casos resueltos y derivaciones — Ensembles, XGBoost y LightGBM

## Caso 1. Resolución guiada del problema central

**Contexto:** Un sistema de crédito compara Random Forest, XGBoost y LightGBM bajo un presupuesto equivalente de cómputo.

**Pregunta:** ¿Cómo combinar árboles y decidir si una mejora justifica costo, tuning y riesgo operativo?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Los tres modelos se entrenan con el mismo split. XGBoost y LightGBM usan eval_set y early stopping; se mide ROC/PR, segundos de entrenamiento, KB del artefacto y latencia de 1,000 filas. Después un bosque se repite con cinco semillas y varias profundidades.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Bagging, Random Forest, Boosting aditivo. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con DART. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Promedio de B árboles.

$$
\hat f_{bag}(x)=\frac{1}{B}\sum_{b=1}^{B}T_b(x)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Actualización de boosting.

$$
F_m(x)=F_{m-1}(x)+\eta h_m(x)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Gradiente y Hessiano usados por XGBoost.

$$
g_i=\frac{\partial L(y_i,\hat y_i)}{\partial \hat y_i},\quad h_i=\frac{\partial^2 L}{\partial \hat y_i^2}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Interpreta la derivada como sensibilidad local; su signo indica dirección, no tamaño causal.

### Pérdida más regularización de árboles.

$$
Obj=\sum_i L(y_i,\hat y_i)+\sum_k\Omega(f_k)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Entrena RandomForest, XGBoost y LightGBM con presupuesto equivalente de tiempo o iteraciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Compara curvas de validación y early stopping cuando aplique.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Analiza sensibilidad a profundidad, learning rate y número de árboles.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Mide desempeño, tiempo, tamaño del artefacto y latencia por 1,000 filas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Repite cinco semillas y reporta media/desviación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Selecciona un modelo y justifica por qué una mejora marginal puede no compensar complejidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Bagging aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Random Forest aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Boosting aditivo aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Shrinkage aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de XGBoost aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de LightGBM aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Early stopping aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Benchmark sistémico aunque la métrica global fuera buena?
