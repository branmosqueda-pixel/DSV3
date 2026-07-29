# Respuestas y criterios de corrección — APIs, FastAPI y Docker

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

## Ejercicio 3 — Define request/response Pydantic con tipos, rangos y mensajes de error

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 4 — Crea `/health`, `/ready`, `/version` y `/predict` y prueba casos válidos/inválidos

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 5 — Carga el modelo una vez al iniciar, no por solicitud

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 6 — Escribe pruebas con TestClient para status codes y contrato

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 7 — Crea Dockerfile con usuario no root, dependencias fijadas y `.dockerignore`

**Respuesta esperada:** una solución reproducible que cumpla la consigna, documente la unidad de análisis y muestre evidencia suficiente para revisar el resultado.

**Qué revisar:**

- El código utiliza rutas relativas y una semilla cuando hay aleatoriedad.
- Los datos se validan antes de aplicar el método.
- Existe un baseline o referencia cuando la actividad compara alternativas.
- La métrica responde a la pregunta y no solo a conveniencia técnica.
- La interpretación distingue resultado, supuesto, limitación y decisión.
- Los artefactos solicitados se guardan con nombres reproducibles.

## Ejercicio 8 — Mide latencia p50/p95 local y prueba lote, timeout y modelo faltante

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

- **Ejercicio 3:** app.py define un esquema Pydantic Loan con rangos de negocio; las entradas inválidas devuelven 422.
- **Ejercicio 4:** La API implementa /health, /ready, /version y /predict y se prueba con TestClient.
- **Ejercicio 5:** El modelo se carga una sola vez mediante lifespan; el middleware genera X-Request-ID sin registrar payloads.
- **Ejercicio 6:** La solución contiene tests reales de códigos, contrato y predicción.
- **Ejercicio 7:** PROYECTO_API incluye Dockerfile con usuario no root, requirements fijado y .dockerignore.
- **Ejercicio 8:** El notebook realiza 100 solicitudes y calcula p50/p95; el proyecto incluye pruebas de modelo faltante y payload inválido.

## Comprobaciones automáticas mínimas

- El notebook o artefacto contiene y utiliza `FastAPI`.
- El notebook o artefacto contiene y utiliza `BaseModel`.
- El notebook o artefacto contiene y utiliza `TestClient`.
- El notebook o artefacto contiene y utiliza `Dockerfile`.
- El notebook o artefacto contiene y utiliza `lifespan`.
- El notebook o artefacto contiene y utiliza `/predict`.
- El notebook o artefacto contiene y utiliza `X-Request-ID`.
