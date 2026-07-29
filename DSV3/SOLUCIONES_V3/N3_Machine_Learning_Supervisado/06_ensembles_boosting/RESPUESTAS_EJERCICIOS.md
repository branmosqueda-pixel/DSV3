# Respuestas y criterios de corrección — Ensembles, XGBoost y LightGBM

> Este documento no sustituye el notebook. El notebook es la evidencia ejecutable; aquí se explica qué debe demostrar cada respuesta. Los valores exactos pueden variar por versiones o semillas, pero las relaciones y validaciones deben conservarse.

## Cómo comparar tu trabajo

Compara primero el contrato de datos, después el método, luego las métricas y finalmente la interpretación. Una cifra parecida no compensa una fuga de información, un split inválido o una conclusión causal injustificada.

## Ejercicio 1 — Comprensión de conceptos

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 2 — Reconocimiento del caso y los datos

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 3 — Entrena RandomForest, XGBoost y LightGBM con presupuesto equivalente de tiempo o iteraciones

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 4 — Compara curvas de validación y early stopping cuando aplique

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 5 — Analiza sensibilidad a profundidad, learning rate y número de árboles

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 6 — Mide desempeño, tiempo, tamaño del artefacto y latencia por 1,000 filas

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 7 — Repite cinco semillas y reporta media/desviación

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 8 — Selecciona un modelo y justifica por qué una mejora marginal puede no compensar complejidad

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 9 — Síntesis del módulo

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Evidencia concreta incluida en V3

- **Ejercicio 3:** La solución entrena RandomForestClassifier, XGBClassifier y LGBMClassifier sobre el mismo split estratificado; calcula ROC AUC y PR AUC.
- **Ejercicio 4:** XGBoost y LightGBM usan conjuntos de evaluación y early stopping; el historial de LightGBM se conserva mediante record_evaluation.
- **Ejercicio 5:** La celda de estabilidad recorre profundidades y cinco semillas; el tratado explica la interacción entre learning_rate, número de árboles y complejidad.
- **Ejercicio 6:** Se miden segundos de entrenamiento, tamaño serializado en KB y latencia por 1,000 filas.
- **Ejercicio 7:** Se reportan media y desviación del AUC para cinco semillas.
- **Ejercicio 8:** La tabla benchmark permite justificar la selección por rendimiento, variabilidad, tamaño y latencia, no solo por la mejor métrica.

## Comprobaciones automáticas mínimas

- El notebook o artefacto contiene y utiliza `XGBClassifier`.
- El notebook o artefacto contiene y utiliza `LGBMClassifier`.
- El notebook o artefacto contiene y utiliza `RandomForestClassifier`.
- El notebook o artefacto contiene y utiliza `.fit(`.
- El notebook o artefacto contiene y utiliza `early_stopping`.
- El notebook o artefacto contiene y utiliza `latency_ms_1000`.
- El notebook o artefacto contiene y utiliza `joblib.dump`.
