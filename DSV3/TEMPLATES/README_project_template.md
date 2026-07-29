# Project title

## Executive summary
State the decision, expected impact, recommendation and main uncertainty in five lines.

## Business problem
- Decision owner:
- Decision frequency:
- Action enabled by the output:
- Cost of false positive / false negative:
- Baseline process:

## Data
Describe sources, observation unit, target, period, exclusions and leakage controls. Link the data card.

## Method
Explain baseline, validation, models, metrics and why they fit the decision.

## Results
Report performance with uncertainty and segment-level errors. Do not report only an aggregate metric.

## Recommendation
Define threshold, workflow, guardrails, owner and review date.

## Reproducibility
```bash
conda env create -f environment.yml
conda activate project-env
pytest
python -m package.train
```

## Repository structure
Document `data/`, `notebooks/`, `src/`, `tests/`, `reports/`, `models/` and `configs/`.

## Limitations and risks
List data, statistical, operational, fairness, privacy and monitoring limitations.
