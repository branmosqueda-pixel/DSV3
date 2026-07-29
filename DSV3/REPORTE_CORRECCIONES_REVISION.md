# Respuesta a la revisión externa

## Hallazgo 1: notebooks resueltos que eran stubs

**Estado: corregido.** Los 46 notebooks de ejemplos y las 46 soluciones fueron sustituidos. `scripts/audit_course_v3.py` analiza el código y falla si detecta una cantidad insuficiente de lógica sustantiva.

## Hallazgo 2: soluciones que no cubrían ejercicios

**Estado: corregido.** Se añadió trazabilidad por módulo. En supervivencia, la solución incluye todos los componentes pedidos: Kaplan–Meier, log-rank, Cox PH, intervalos, proporcionalidad y perfiles 3/6/12. En API y boosting se añadieron proyectos/scripts independientes además del notebook.

## Hallazgo 3: teoría uniforme y superficial

**Estado: corregido.** La teoría se reescribió con una extensión variable según complejidad. La cobertura por módulo se encuentra entre aproximadamente 4,000 y 7,000 palabras en cuatro archivos principales. Se eliminaron frases repetitivas identificadas en la auditoría y se añadieron mecanismos, supuestos, diagnósticos, derivaciones, casos frontera y decisiones operativas.

## Hallazgo 4: LaTeX roto

**Estado: corregido.** La auditoría no detecta comandos con doble escape. El control se ejecuta con `python scripts/audit_course_v3.py`.

## Validación adicional

43 notebooks se ejecutaron correctamente en el entorno de construcción. Tres quedaron pendientes de ejecución local por dependencias ausentes en ese entorno —`lifelines`, `mlflow` y `pyarrow`—, aunque están incluidas en el entorno del curso y fueron validados por sintaxis y cobertura. Consulta `AUDITORIA/VALIDACION_DE_EJECUCION.md`.
