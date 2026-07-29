# Reto aplicado — Validación, métricas, desbalance y selección

## Situación

Los datos están desbalanceados y agrupados; una partición aleatoria produce una estimación optimista.

El laboratorio ya te indicó una secuencia. En este reto debes decidir cómo organizarla y justificar alternativas.

## Encargo

Diseñar validación temporal y por grupos.

## Requisitos obligatorios

1. Formula decisión, usuario, frecuencia y costo de error.
2. Define contrato y valida la entrada `DATOS/clean/fintech_loans.csv`.
3. Construye un baseline verificable.
4. Aplica al menos dos conceptos del módulo: cross-validation, PR-AUC, ROC-AUC, F1, imbalance.
5. Compara alternativas con el mismo protocolo.
6. Analiza al menos tres errores, casos límite o subgrupos.
7. Entrega Protocolo de evaluación y tabla de resultados.
8. Incluye comandos de reproducción, dependencias y una retrospectiva.

## Preguntas de decisión

- ¿Qué opción implementarías y por qué?
- ¿Qué resultado podría cambiar tu decisión?
- ¿Qué no puedes concluir?
- ¿Dónde podría fallar en producción o en otro periodo?
- ¿Cuál es el siguiente experimento o dato con mayor valor esperado?

## Rúbrica resumida

- Formulación y contrato: 15 puntos.
- Corrección técnica y reproducibilidad: 25 puntos.
- Baseline y evaluación justa: 20 puntos.
- Análisis de errores/supuestos: 15 puntos.
- Decisión y comunicación: 15 puntos.
- Calidad de repositorio y pruebas: 10 puntos.

**Aprobación:** 80/100 y cero criterios críticos omitidos.
