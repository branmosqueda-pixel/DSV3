# Respuestas y criterios de corrección — Análisis de supervivencia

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

## Ejercicio 3 — Explica duración, evento y censura y valida que cada fila tenga definición temporal coherente

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 4 — Estima Kaplan–Meier general y por contrato

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 5 — Usa log-rank con cautela y acompaña con curvas e intervalos

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 6 — Ajusta CoxPH e interpreta hazard ratios con intervalos

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 7 — Prueba proporcionalidad y propone estratificación o efectos temporales ante violaciones

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 8 — Crea perfiles de riesgo a 3, 6 y 12 meses sin convertir hazard directamente en probabilidad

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

- **Ejercicio 3:** Se validan duración positiva y evento binario antes de ajustar modelos.
- **Ejercicio 4:** Se ajusta Kaplan–Meier general y por contrato, con supervivencia a 6/12 meses y mediana cuando está definida.
- **Ejercicio 5:** Se ejecuta logrank_test entre contratos y se conserva su valor p junto con curvas/grupos.
- **Ejercicio 6:** Se ajusta CoxPHFitter con codificación de categorías y se exportan hazard ratios, intervalos y valores p.
- **Ejercicio 7:** Se ejecuta check_assumptions; el tratado explica residuos de Schoenfeld, estratificación y efectos temporales.
- **Ejercicio 8:** predict_survival_function produce S(3), S(6) y S(12); el riesgo acumulado se interpreta como 1-S(t), no como hazard.

## Comprobaciones automáticas mínimas

- El notebook o artefacto contiene y utiliza `KaplanMeierFitter`.
- El notebook o artefacto contiene y utiliza `logrank_test`.
- El notebook o artefacto contiene y utiliza `CoxPHFitter`.
- El notebook o artefacto contiene y utiliza `check_assumptions`.
- El notebook o artefacto contiene y utiliza `predict_survival_function`.
