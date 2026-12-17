"""Train the sequence classifier and persist model metadata."""
import json

import tensorflow as tf

from src.config import EPOCHS, LABELS_PATH, MODEL_DIR, MODEL_PATH, RANDOM_SEED
from src.dataset import make_datasets
from src.model import build_model


def main():
    tf.keras.utils.set_random_seed(RANDOM_SEED)
    train_ds, val_ds, class_names, _ = make_datasets()
    if len(class_names) < 2:
        raise ValueError("At least two gesture labels are required.")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    LABELS_PATH.write_text(json.dumps(class_names, indent=2), encoding="utf-8")

    model = build_model(num_classes=len(class_names))
    model.summary()
    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(
            MODEL_PATH, monitor="val_accuracy", mode="max", save_best_only=True
        ),
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=7, restore_best_weights=True
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.5, patience=3, min_lr=1e-6
        ),
        tf.keras.callbacks.CSVLogger(MODEL_DIR / "training_log.csv"),
    ]
    model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=EPOCHS,
        callbacks=callbacks,
    )
    print(f"Best model: {MODEL_PATH}")
    print(f"Class mapping: {LABELS_PATH}")


if __name__ == "__main__":
    main()
