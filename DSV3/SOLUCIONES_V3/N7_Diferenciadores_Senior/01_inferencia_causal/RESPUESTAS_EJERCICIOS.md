# Respuestas y criterios de corrección — Inferencia causal aplicada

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

## Ejercicio 3 — Define tratamiento, resultado, población, horizonte y estimando causal

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 4 — Dibuja DAG con engagement, ingreso, campaña y gasto

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 5 — Estima asociación cruda y ajustada y explica por qué difieren

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 6 — Aplica propensity score/matching o weighting con diagnósticos de balance

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 7 — Simula un confundidor no observado y realiza sensibilidad cualitativa/cuantitativa

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 8 — Compara con un diseño DiD hipotético y enumera supuestos falsificables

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

- **Estimación observacional:** Compara asociación cruda y ajuste por covariables con errores robustos.
- **Propensity/IPTW:** Estima propensity score, recorta extremos, calcula pesos y diagnostica SMD antes/después.
- **Sensibilidad:** Perturba el resultado con un confundidor no observado simulado y observa estabilidad del efecto.
- **Diferencias en diferencias:** Construye panel, interacción tratamiento×post y errores agrupados por unidad.

## Comprobaciones automáticas mínimas

- El notebook o artefacto contiene y utiliza `LogisticRegression`.
- El notebook o artefacto contiene y utiliza `WLS`.
- El notebook o artefacto contiene y utiliza `smd_before`.
- El notebook o artefacto contiene y utiliza `smd_after`.
- El notebook o artefacto contiene y utiliza `interaction`.
- El notebook o artefacto contiene y utiliza `cov_type='cluster'`.
