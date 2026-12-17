"""Classification reports and confusion-matrix export."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, f1_score


def report_metrics(y_true, probabilities, class_names, output_path):
    predictions = np.argmax(probabilities, axis=1)
    print(f"Accuracy: {np.mean(predictions == y_true):.4f}")
    print(f"Macro F1: {f1_score(y_true, predictions, average='macro', zero_division=0):.4f}")
    print(classification_report(y_true, predictions, labels=np.arange(len(class_names)), target_names=class_names, zero_division=0))

    matrix = confusion_matrix(y_true, predictions, labels=np.arange(len(class_names)))
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(max(8, len(class_names) * 0.65), max(7, len(class_names) * 0.55)))
    plot = ax.imshow(matrix, cmap="Blues")
    fig.colorbar(plot, ax=ax)
    ax.set(title="Gesture Classification Confusion Matrix", xlabel="Predicted", ylabel="Actual")
    ax.set_xticks(range(len(class_names)), labels=class_names, rotation=90)
    ax.set_yticks(range(len(class_names)), labels=class_names)
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)
    print(f"Confusion matrix saved to {output}")
