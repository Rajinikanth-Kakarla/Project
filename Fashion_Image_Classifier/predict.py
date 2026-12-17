"""Predict the clothing category in a single image."""
import argparse

import tensorflow as tf

from src.config import CLASS_NAMES, MODEL_PATH
from src.utils import load_image


def main():
    parser = argparse.ArgumentParser(
        description="Classify a clothing image with the trained Fashion-MNIST CNN."
    )
    parser.add_argument("--image", required=True, help="Path to an image file")
    args = parser.parse_args()

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model not found at {MODEL_PATH}. Run 'python train.py' first."
        )

    image = load_image(args.image)
    model = tf.keras.models.load_model(MODEL_PATH)
    probabilities = model.predict(image, verbose=0)[0]
    best_index = int(tf.argmax(probabilities))

    print(f"Prediction: {CLASS_NAMES[best_index]}")
    print(f"Confidence: {probabilities[best_index]:.2%}")


if __name__ == "__main__":
    main()
