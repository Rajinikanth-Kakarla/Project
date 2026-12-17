"""Train the Fashion-MNIST CNN and save the best validation model."""
import tensorflow as tf

from src.config import EPOCHS, MODEL_DIR, MODEL_PATH, RANDOM_SEED
from src.data_loader import load_dataset
from src.model import build_model


def main():
    tf.keras.utils.set_random_seed(RANDOM_SEED)
    train_data, validation_data, _ = load_dataset()
    model = build_model()
    model.summary()

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=2, restore_best_weights=True
        ),
        tf.keras.callbacks.ModelCheckpoint(
            filepath=MODEL_PATH,
            monitor="val_accuracy",
            save_best_only=True,
        ),
    ]

    model.fit(
        train_data,
        epochs=EPOCHS,
        validation_data=validation_data,
        callbacks=callbacks,
        verbose=1,
    )
    print(f"\nBest model saved to: {MODEL_PATH}")


if __name__ == "__main__":
    main()
