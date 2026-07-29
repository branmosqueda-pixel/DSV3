# Reto aplicado — Pruebas de hipótesis y tamaño de efecto

## Situación

Una promoción parece mejorar conversión, pero debe determinarse si la diferencia es compatible con azar y si vale económicamente.

El laboratorio ya te indicó una secuencia. En este reto debes decidir cómo organizarla y justificar alternativas.

## Encargo

Auditar un análisis con p-hacking y corregirlo.

## Requisitos obligatorios

1. Formula decisión, usuario, frecuencia y costo de error.
2. Define contrato y valida la entrada `DATOS/clean/marketing_ab_test.csv`.
3. Construye un baseline verificable.
4. Aplica al menos dos conceptos del módulo: t-test, chi-cuadrada, Mann-Whitney, efecto, múltiples pruebas.
5. Compara alternativas con el mismo protocolo.
6. Analiza al menos tres errores, casos límite o subgrupos.
7. Entrega Informe estadístico con tamaño de efecto y limitaciones.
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
