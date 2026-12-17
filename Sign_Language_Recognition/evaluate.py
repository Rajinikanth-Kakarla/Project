"""Evaluate the saved sequence classifier on the held-out split."""
from src.config import DATA_DIR, MODEL_PATH, OUTPUT_DIR
from src.dataset import make_datasets
from src.inference import load_model_artifacts
from src.metrics import report_metrics


def main():
    _, val_ds, class_names, (_, y_true) = make_datasets(DATA_DIR)
    model, saved_labels = load_model_artifacts(MODEL_PATH)
    if saved_labels != class_names:
        raise ValueError("Dataset labels differ from the trained model's labels.")
    probabilities = model.predict(val_ds, verbose=1)
    report_metrics(
        y_true, probabilities, class_names,
        OUTPUT_DIR / "confusion_matrix.png",
    )


if __name__ == "__main__":
    main()
