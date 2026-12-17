"""Evaluation metrics and confusion-matrix visualization."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, f1_score


def evaluate_predictions(y_true, probabilities, class_names, output_path):
    predictions = np.argmax(probabilities, axis=1)
    accuracy = float(np.mean(predictions == y_true))
    macro_f1 = float(f1_score(y_true, predictions, average="macro", zero_division=0))
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Macro F1: {macro_f1:.4f}")
    print("\nPer-class report:")
    print(classification_report(
        y_true, predictions, labels=np.arange(len(class_names)),
        target_names=class_names, zero_division=0
    ))

    matrix = confusion_matrix(y_true, predictions, labels=np.arange(len(class_names)))
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots(figsize=(15, 13))
    image = axis.imshow(matrix, cmap="Blues")
    figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)
    axis.set(
        title="Traffic Sign Recognition — Confusion Matrix",
        xlabel="Predicted class", ylabel="True class",
    )
    axis.set_xticks(np.arange(len(class_names)))
    axis.set_yticks(np.arange(len(class_names)))
    axis.set_xticklabels(class_names, rotation=90, fontsize=7)
    axis.set_yticklabels(class_names, fontsize=7)
    figure.tight_layout()
    figure.savefig(output, dpi=160)
    plt.close(figure)
    print(f"Confusion matrix saved to: {output}")
    return {"accuracy": accuracy, "macro_f1": macro_f1}
