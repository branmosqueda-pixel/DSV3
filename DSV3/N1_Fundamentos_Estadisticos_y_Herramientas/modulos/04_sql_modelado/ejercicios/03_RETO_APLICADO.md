# Reto aplicado — SQL, SQLite, DuckDB y modelado analítico

## Situación

La dirección necesita ventas, clientes y productos integrados sin depender de transformaciones manuales.

El laboratorio ya te indicó una secuencia. En este reto debes decidir cómo organizarla y justificar alternativas.

## Encargo

Diseñar un modelo estrella y comparar consultas en SQLite y DuckDB.

## Requisitos obligatorios

1. Formula decisión, usuario, frecuencia y costo de error.
2. Define contrato y valida la entrada `DATOS/database/ds_senior.db`.
3. Construye un baseline verificable.
4. Aplica al menos dos conceptos del módulo: joins, CTE, window functions, modelo estrella, índices.
5. Compara alternativas con el mismo protocolo.
6. Analiza al menos tres errores, casos límite o subgrupos.
7. Entrega DDL, consultas, diagrama lógico y benchmark.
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
