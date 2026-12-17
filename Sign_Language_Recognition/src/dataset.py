"""Load collected sequence files and build stratified TensorFlow datasets."""
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split

from src.config import BATCH_SIZE, FEATURES_PER_FRAME, RANDOM_SEED, SEQUENCE_LENGTH, VALIDATION_SPLIT


def load_sequences(data_dir):
    root = Path(data_dir)
    if not root.is_dir():
        raise FileNotFoundError(f"No sequence dataset at {root}. Run collect_data.py first.")
    class_dirs = sorted(path for path in root.iterdir() if path.is_dir())
    if len(class_dirs) < 2:
        raise ValueError("Collect at least two gesture classes before training.")

    samples, labels = [], []
    class_names = [path.name for path in class_dirs]
    for label, folder in enumerate(class_dirs):
        files = sorted(folder.glob("*.npz"))
        if len(files) < 2:
            raise ValueError(f"Class '{folder.name}' needs at least two sequence files.")
        for file_path in files:
            with np.load(file_path) as data:
                sequence = np.asarray(data["sequence"], dtype=np.float32)
            if sequence.ndim != 2 or sequence.shape[1] != FEATURES_PER_FRAME:
                raise ValueError(f"Invalid sequence shape in {file_path}: {sequence.shape}")
            if len(sequence) != SEQUENCE_LENGTH:
                raise ValueError(f"Expected {SEQUENCE_LENGTH} frames in {file_path}.")
            samples.append(sequence)
            labels.append(label)

    return np.stack(samples), np.asarray(labels, dtype=np.int32), class_names


def make_datasets(data_dir, batch_size=BATCH_SIZE):
    x, y, class_names = load_sequences(data_dir)
    x_train, x_val, y_train, y_val = train_test_split(
        x, y, test_size=VALIDATION_SPLIT, random_state=RANDOM_SEED,
        stratify=y,
    )
    train_ds = tf.data.Dataset.from_tensor_slices((x_train, y_train))
    train_ds = train_ds.shuffle(len(x_train), seed=RANDOM_SEED).batch(batch_size).prefetch(tf.data.AUTOTUNE)
    val_ds = tf.data.Dataset.from_tensor_slices((x_val, y_val))
    val_ds = val_ds.batch(batch_size).prefetch(tf.data.AUTOTUNE)
    return train_ds, val_ds, class_names, (x_val, y_val)
