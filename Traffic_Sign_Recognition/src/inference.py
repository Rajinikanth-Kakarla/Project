"""Reusable image prediction helpers."""
import json
from pathlib import Path

import numpy as np
import tensorflow as tf

from src.config import CLASS_NAMES_PATH, IMAGE_SIZE, MODEL_PATH


def load_artifacts(model_path=MODEL_PATH, names_path=CLASS_NAMES_PATH):
    model_path, names_path = Path(model_path), Path(names_path)
    if not model_path.is_file() or not names_path.is_file():
        raise FileNotFoundError("Model files not found. Train the model first with train.py.")
    model = tf.keras.models.load_model(model_path)
    class_names = json.loads(names_path.read_text(encoding="utf-8"))
    return model, class_names


def prepare_image(image_path):
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    image = tf.keras.utils.load_img(path, target_size=IMAGE_SIZE, color_mode="rgb")
    array = tf.keras.utils.img_to_array(image)
    return tf.expand_dims(array, axis=0)


def predict_image(model, class_names, image_path):
    probabilities = model.predict(prepare_image(image_path), verbose=0)[0]
    top_indices = np.argsort(probabilities)[::-1][:5]
    return [
        {"class_id": int(index), "class_name": class_names[index], "confidence": float(probabilities[index])}
        for index in top_indices
    ]
