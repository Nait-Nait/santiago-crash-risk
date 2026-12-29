"""Metrics and decision threshold."""

import numpy as np
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)


def ks_threshold(y, score):
    """Threshold with the largest separation between classes (KS statistic)."""
    fpr, tpr, thresholds = roc_curve(y, score)
    separation = tpr - fpr
    best = int(np.argmax(separation))
    return float(thresholds[best]), float(separation[best])


def compute_metrics(y, score, threshold=0.5):
    prediction = (np.asarray(score) >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, prediction).ravel()
    return {
        "roc_auc": roc_auc_score(y, score),
        "average_precision": average_precision_score(y, score),
        "balanced_accuracy": balanced_accuracy_score(y, prediction),
        "precision": precision_score(y, prediction),
        "recall": recall_score(y, prediction),
        "specificity": tn / (tn + fp),
        "f1": f1_score(y, prediction),
    }
