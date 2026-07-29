# Casos resueltos y derivaciones — CI/CD para código y modelos

## Caso 1. Resolución guiada del problema central

**Contexto:** Cada pull request debe pasar tests, lint, cobertura, seguridad y umbral mínimo de modelo.

**Pregunta:** ¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se genera un workflow YAML de GitHub Actions y se valida con PyYAML. Una política local combina cobertura, tests y métrica para decidir release.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Continuous integration, Continuous delivery, Workflow. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con SBOM. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define eventos de pull request y rama principal y permisos mínimos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea workflow con instalación, lint, tests y artefacto de cobertura.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Añade prueba de construcción de imagen y escaneo/validación básica.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Usa caché con una clave dependiente del lockfile y explica invalidación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Versiona artefactos con tag o SHA y evita `latest` como única referencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña rollback y una promoción manual para producción con environment protegido.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Continuous integration aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Continuous delivery aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Workflow aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Gates aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Artifact promotion aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Secrets aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Rollback aunque la métrica global fuera buena?
