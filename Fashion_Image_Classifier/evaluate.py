"""Evaluate the saved model on the Fashion-MNIST test split."""
import tensorflow as tf

from src.config import MODEL_PATH
from src.data_loader import load_dataset


def main():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model not found at {MODEL_PATH}. Run 'python train.py' first."
        )

    _, test_data, _, _ = load_dataset()
    model = tf.keras.models.load_model(MODEL_PATH)
    loss, accuracy = model.evaluate(test_data, verbose=1)
    print(f"Test loss: {loss:.4f}")
    print(f"Test accuracy: {accuracy:.2%}")


if __name__ == "__main__":
    main()
