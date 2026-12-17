"""Small helper functions used by the command-line scripts."""
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image, UnidentifiedImageError

from src.config import IMAGE_HEIGHT, IMAGE_WIDTH


def load_image(image_path):
    """Load an image as a normalized 28x28 grayscale model input."""
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")

    try:
        with Image.open(path) as image:
            image = image.convert("L").resize(
                (IMAGE_WIDTH, IMAGE_HEIGHT), Image.Resampling.LANCZOS
            )
            pixels = np.asarray(image, dtype=np.float32) / 255.0
    except UnidentifiedImageError as error:
        raise ValueError(f"Unsupported or invalid image: {path}") from error

    # Fashion-MNIST items are light on a dark background. Invert typical
    # dark-background photos only when the image is predominantly dark.
    if pixels.mean() < 0.5:
        pixels = 1.0 - pixels

    return tf.convert_to_tensor(pixels[None, ..., None], dtype=tf.float32)
