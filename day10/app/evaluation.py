"""Retrieval, classification, and latency evaluation metrics."""

import math


def recall_at_k(expected: list[str], results: list[list[str]], k: int) -> float:
    """Fraction of queries whose expected document appears in the top k results."""
    if not expected:
        return 0.0
    hits = sum(doc in found[:k] for doc, found in zip(expected, results, strict=True))
    return hits / len(expected)


def mean_reciprocal_rank(expected: list[str], results: list[list[str]]) -> float:
    """Average 1 / rank of the first matching expected document across queries."""
    if not expected:
        return 0.0
    total = 0.0
    for doc, found in zip(expected, results, strict=True):
        if doc in found:
            total += 1 / (found.index(doc) + 1)
    return total / len(expected)


def precision_recall_f1(truth: list[str], guess: list[str], label: str) -> tuple[float, ...]:
    """Compute per-class (precision, recall, f1) for a target label."""
    tp = sum(t == label and g == label for t, g in zip(truth, guess, strict=True))
    fp = sum(t != label and g == label for t, g in zip(truth, guess, strict=True))
    fn = sum(t == label and g != label for t, g in zip(truth, guess, strict=True))
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return precision, recall, f1


def percentile(values: list[float], percent: float) -> float:
    """Nearest-rank percentile: p95 is the value 95% of samples stay at or below."""
    if not values:
        return 0.0
    ordered = sorted(values)
    index = max(0, math.ceil(percent / 100 * len(ordered)) - 1)
    return ordered[min(index, len(ordered) - 1)]
