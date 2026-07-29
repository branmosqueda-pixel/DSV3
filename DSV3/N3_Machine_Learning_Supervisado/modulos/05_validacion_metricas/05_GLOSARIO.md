# Glosario — Validación, métricas, desbalance y selección

## cross-validation

Cross-validation repite entrenamiento/validación en particiones para estimar variabilidad. La estrategia debe respetar tiempo, grupos y dependencia.

## PR-AUC

PR-AUC resume precisión y recall y suele ser más informativa cuando la clase positiva es rara.

## ROC-AUC

ROC-AUC mide ranking entre clases a través de umbrales, pero puede verse optimista con clases muy desbalanceadas.

## F1

F1 es la media armónica de precisión y recall en un umbral. Ignora verdaderos negativos y costos monetarios.

## imbalance

El desbalance afecta métricas y decisiones. Re-muestreo, pesos y umbrales deben evaluarse solo dentro de entrenamiento.

## Baseline

Un baseline es una solución simple y competitiva que define el mínimo que un método complejo debe superar.

## Reproducibilidad

Un resultado es reproducible cuando otra persona, con instrucciones y artefactos declarados, obtiene el mismo resultado o uno dentro de tolerancias definidas.
