# Casos resueltos y derivaciones — APIs de inferencia con FastAPI y Docker

## Caso 1. Resolución guiada del problema central

**Contexto:** Un modelo de default debe responder online sin cargarse en cada solicitud.

**Pregunta:** ¿Cómo exponer un modelo con contrato, disponibilidad, pruebas y aislamiento reproducible?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se entrena y serializa un modelo; el notebook escribe app.py con /health, /ready, /version y /predict, TestClient valida 200/422 y mide p50/p95. Dockerfile instala dependencias y usa appuser.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Contrato HTTP, Pydantic, Lifespan. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con async I/O. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Descomposición de latencia.

$$
L_{total}=L_{red}+L_{validacion}+L_{features}+L_{modelo}+L_{serializacion}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Ley de Little aproximada con unidades consistentes.

$$
concurrency\approx throughput\times latency
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define request/response Pydantic con tipos, rangos y mensajes de error.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea `/health`, `/ready`, `/version` y `/predict` y prueba casos válidos/inválidos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Carga el modelo una vez al iniciar, no por solicitud.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Escribe pruebas con TestClient para status codes y contrato.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea Dockerfile con usuario no root, dependencias fijadas y `.dockerignore`.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Mide latencia p50/p95 local y prueba lote, timeout y modelo faltante.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Contrato HTTP aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Pydantic aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Lifespan aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Health vs readiness aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Idempotencia y request ID aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Docker image aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Latencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Fallos aunque la métrica global fuera buena?
