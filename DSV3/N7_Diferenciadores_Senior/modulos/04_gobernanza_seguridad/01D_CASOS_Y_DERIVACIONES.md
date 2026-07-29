# Casos resueltos y derivaciones — Gobernanza, seguridad y riesgo de modelos

## Caso 1. Resolución guiada del problema central

**Contexto:** Un modelo usa datos de clientes y puede influir en decisiones sensibles.

**Pregunta:** ¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se clasifican columnas, se construye registro de cuatro riesgos y una model card que prohíbe rechazo automático.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Data classification, Least privilege, Threat modeling. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con NIST AI RMF. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Matriz simple antes de controles.

$$
Riesgo\ inherente=Impacto\times Probabilidad
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Comprueba que el resultado permanezca entre 0 y 1 y que los eventos condicionantes tengan probabilidad positiva.

### Aproximación de priorización.

$$
Riesgo\ residual=Riesgo\ inherente\times(1-Eficacia\ del\ control)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Clasifica campos por sensibilidad y define minimización, retención y propósito.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Construye matriz RBAC por rol, recurso y acción con mínimo privilegio.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Realiza threat model de ingestión, entrenamiento, registro y endpoint.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Evalúa métricas por subgrupo y distingue disparidad estadística de conclusión legal.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea risk register con probabilidad, impacto, control, propietario y riesgo residual.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña evidencia de auditoría y proceso de aprobación/retiro del modelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Data classification aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Least privilege aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Threat modeling aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Model card aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Risk register aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Lineage y audit trail aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Security ML aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Governance process aunque la métrica global fuera buena?
