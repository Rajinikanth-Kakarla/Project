"""Load collected sequence files and build stratified TensorFlow datasets."""
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split

from src.config import (
    BATCH_SIZE, FEATURES_PER_FRAME, RANDOM_SEED, SEQUENCE_LENGTH,
    VALIDATION_SPLIT,
)


def load_sequences(data_dir):
    root = Path(data_dir)
    if not root.is_dir():
        raise FileNotFoundError(
            f"No sequence dataset at {root}. Run collect_data.py first."
        )
    class_dirs = sorted(path for path in root.iterdir() if path.is_dir())
    if len(class_dirs) < 2:
        raise ValueError("Collect at least two gesture classes before training.")

    samples, labels = [], []
    class_names = [path.name for path in class_dirs]
    for label, folder in enumerate(class_dirs):
        files = sorted(folder.glob("*.npz"))
        if len(files) < 2:
            raise ValueError(f"Class '{folder.name}' needs at least two sequences.")
        for file_path in files:
            with np.load(file_path) as data:
                sequence = np.asarray(data["sequence"], dtype=np.float32)
            expected = (SEQUENCE_LENGTH, FEATURES_PER_FRAME)
            if sequence.shape != expected:
                raise ValueError(f"Expected {expected} in {file_path}, got {sequence.shape}")
            if not np.isfinite(sequence).all():
                raise ValueError(f"Non-finite values found in {file_path}")
            samples.append(sequence)
            labels.append(label)

    return np.stack(samples), np.asarray(labels, dtype=np.int32), class_names


def make_datasets(data_dir, batch_size=BATCH_SIZE):
    x, y, class_names = load_sequences(data_dir)
    counts = np.bincount(y, minlength=len(class_names))
    if np.min(counts) < 2:
        raise ValueError("Each class needs at least two samples for stratified splitting.")

    # Ensure validation can contain at least one sample per class while
    # retaining at least one training sample per class.
    validation_count = max(
        int(np.ceil(len(y) * VALIDATION_SPLIT)),
        len(class_names),
    )
    if validation_count > len(y) - len(class_names):
        raise ValueError(
            "Not enough sequences for a stratified train/validation split. "
            "Collect more samples per gesture class."
        )

    x_train, x_val, y_train, y_val = train_test_split(
        x, y, test_size=validation_count,
        random_state=RANDOM_SEED, stratify=y,
    )
    train_ds = tf.data.Dataset.from_tensor_slices((x_train, y_train))
    train_ds = (
        train_ds.shuffle(len(x_train), seed=RANDOM_SEED)
        .batch(batch_size)
        .prefetch(tf.data.AUTOTUNE)
    )
    val_ds = tf.data.Dataset.from_tensor_slices((x_val, y_val))
    val_ds = val_ds.batch(batch_size).prefetch(tf.data.AUTOTUNE)
    return train_ds, val_ds, class_names, (x_val, y_val)
