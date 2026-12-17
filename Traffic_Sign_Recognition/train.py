"""Train the transfer-learning classifier; optionally fine-tune its backbone."""
import argparse
import json

import tensorflow as tf

from src.config import (
    CLASS_NAMES_PATH, DEFAULT_DATA_DIR, EPOCHS if False else INITIAL_EPOCHS,
    FINE_TUNE_EPOCHS, FINE_TUNE_LEARNING_RATE, MODEL_DIR, MODEL_PATH,
    RANDOM_SEED,
)
from src.data import load_splits
from src.model import build_model, compile_for_fine_tuning


def make_callbacks():
    return [
        tf.keras.callbacks.ModelCheckpoint(
            MODEL_PATH, monitor="val_accuracy", mode="max", save_best_only=True
        ),
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=3, restore_best_weights=True
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.3, patience=2, min_lr=1e-6
        ),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR))
    parser.add_argument("--epochs", type=int, default=INITIAL_EPOCHS)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--fine-tune", action="store_true")
    args = parser.parse_args()

    tf.keras.utils.set_random_seed(RANDOM_SEED)
    train_ds, val_ds, class_names, _ = load_splits(args.data_dir, args.batch_size)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    CLASS_NAMES_PATH.write_text(json.dumps(class_names, indent=2), encoding="utf-8")

    model, backbone = build_model(num_classes=len(class_names))
    model.summary()
    model.fit(train_ds, validation_data=val_ds, epochs=args.epochs, callbacks=make_callbacks())

    if args.fine_tune:
        print("\nStarting fine-tuning of upper MobileNetV2 layers...")
        compile_for_fine_tuning(model, backbone, FINE_TUNE_LEARNING_RATE)
        model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=args.epochs + FINE_TUNE_EPOCHS,
            initial_epoch=args.epochs,
            callbacks=make_callbacks(),
        )

    # Restore the best validation checkpoint and write the final artifact.
    best_model = tf.keras.models.load_model(MODEL_PATH)
    best_model.save(MODEL_PATH)
    print(f"Model saved to: {MODEL_PATH}")
    print(f"Class mapping saved to: {CLASS_NAMES_PATH}")


if __name__ == "__main__":
    main()
