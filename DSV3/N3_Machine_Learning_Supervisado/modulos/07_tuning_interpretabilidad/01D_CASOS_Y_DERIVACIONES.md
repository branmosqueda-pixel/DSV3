# Casos resueltos y derivaciones — Tuning e interpretabilidad

## Caso 1. Resolución guiada del problema central

**Contexto:** Se optimiza un bosque por average precision y se necesita justificar qué señales usa.

**Pregunta:** ¿Cómo buscar hiperparámetros sin sobreajustar la validación y explicar un modelo sin convertir explicaciones en causalidad?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** RandomizedSearchCV elige un bosque usando folds; test permanece aparte. TreeSHAP calcula contribuciones y se listan features por media absoluta.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Espacio de búsqueda, Random search, Optimización bayesiana. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con Optuna pruning. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Valor de Shapley.

$$
\phi_i=\sum_{S\subseteq F\setminus\{i\}}\frac{|S|!(M-|S|-1)!}{M!}[f(S\cup\{i\})-f(S)]
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define espacio de búsqueda razonado y presupuesto antes de ejecutar Optuna o RandomizedSearch.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Usa nested CV o un test final aislado para estimar optimismo de tuning.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Genera SHAP global, dependencia y explicaciones locales para casos correctos y errores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Compara SHAP con permutation importance y coeficientes/importancias nativas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea variables correlacionadas artificialmente y observa cómo se reparte la atribución.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Redacta una explicación para negocio que no confunda contribución predictiva con causalidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Espacio de búsqueda aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Random search aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Optimización bayesiana aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Nested validation aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de SHAP aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Importancia global/local aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estabilidad aunque la métrica global fuera buena?
