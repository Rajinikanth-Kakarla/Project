"""Load trained artifacts and perform gesture sequence inference."""
import json
from pathlib import Path

import numpy as np
import tensorflow as tf

from src.config import LABELS_PATH, MODEL_PATH
from src.features import fit_sequence


def load_model_artifacts(model_path=MODEL_PATH, labels_path=LABELS_PATH):
    model_path, labels_path = Path(model_path), Path(labels_path)
    if not model_path.is_file() or not labels_path.is_file():
        raise FileNotFoundError("Trained model or labels are missing. Run train.py first.")
    model = tf.keras.models.load_model(model_path)
    labels = json.loads(labels_path.read_text(encoding="utf-8"))
    if len(labels) != model.output_shape[-1]:
        raise ValueError("Label mapping does not match model output dimensions.")
    return model, labels


def predict_sequence(model, labels, frames):
    sequence = fit_sequence(frames, model.input_shape[1])
    scores = model.predict(sequence[None, ...], verbose=0)[0]
    ranked = np.argsort(scores)[::-1][:min(3, len(labels))]
    return [(labels[int(i)], float(scores[i])) for i in ranked]
