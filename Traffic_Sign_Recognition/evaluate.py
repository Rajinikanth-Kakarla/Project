"""Evaluate a trained model on a held-out validation split."""
import argparse

from src.config import DEFAULT_DATA_DIR, MODEL_PATH, OUTPUT_DIR
from src.data import load_splits
from src.inference import load_artifacts
from src.metrics import evaluate_predictions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR))
    parser.add_argument("--batch-size", type=int, default=32)
    args = parser.parse_args()

    model, class_names = load_artifacts()
    _, val_ds, discovered_names, _ = load_splits(args.data_dir, args.batch_size)
    if class_names != discovered_names:
        raise ValueError("Dataset class folders do not match the model's saved class mapping.")

    y_true = []
    for _, labels in val_ds:
        y_true.extend(labels.numpy().tolist())
    probabilities = model.predict(val_ds, verbose=1)
    evaluate_predictions(y_true, probabilities, class_names, OUTPUT_DIR / "confusion_matrix.png")


if __name__ == "__main__":
    main()
