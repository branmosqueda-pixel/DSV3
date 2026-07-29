from __future__ import annotations
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class CostMatrix:
    false_positive: float
    false_negative: float
    true_positive: float = 0.0
    true_negative: float = 0.0


def expected_binary_cost(y_true: np.ndarray, y_prob: np.ndarray, threshold: float, costs: CostMatrix) -> float:
    pred = (y_prob >= threshold).astype(int)
    y_true = np.asarray(y_true).astype(int)
    fp = np.sum((pred == 1) & (y_true == 0))
    fn = np.sum((pred == 0) & (y_true == 1))
    tp = np.sum((pred == 1) & (y_true == 1))
    tn = np.sum((pred == 0) & (y_true == 0))
    return float(fp*costs.false_positive + fn*costs.false_negative + tp*costs.true_positive + tn*costs.true_negative)
