"""Dataset discovery, stratified splitting, and input-pipeline creation."""
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split

from src.config import BATCH_SIZE, IMAGE_SIZE, RANDOM_SEED, VALIDATION_SPLIT


def discover_images(data_dir):
    """Return image paths, integer labels, and sorted class folder names."""
    root = Path(data_dir)
    if not root.is_dir():
        raise FileNotFoundError(
            f"Dataset directory not found: {root}\n"
            "See README.md for the expected GTSRB folder layout."
        )

    class_dirs = sorted(path for path in root.iterdir() if path.is_dir())
    if len(class_dirs) != 43:
        raise ValueError(
            f"Expected 43 class directories, found {len(class_dirs)} in {root}"
        )

    extensions = {".png", ".jpg", ".jpeg", ".ppm", ".bmp"}
    paths, labels = [], []
    for label, class_dir in enumerate(class_dirs):
        images = sorted(
            path for path in class_dir.rglob("*")
            if path.is_file() and path.suffix.lower() in extensions
        )
        if not images:
            raise ValueError(f"No supported images found in {class_dir}")
        paths.extend(str(path) for path in images)
        labels.extend([label] * len(images))

    return np.asarray(paths), np.asarray(labels, dtype=np.int32), [p.name for p in class_dirs]


def _decode_image(path, label, training=False):
    image_bytes = tf.io.read_file(path)
    image = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
    image.set_shape([None, None, 3])
    image = tf.image.resize(image, IMAGE_SIZE, antialias=True)
    image = tf.cast(image, tf.float32)
    return image, label


def make_dataset(paths, labels, training=False, batch_size=BATCH_SIZE):
    dataset = tf.data.Dataset.from_tensor_slices((paths, labels))
    if training:
        dataset = dataset.shuffle(
            buffer_size=len(paths), seed=RANDOM_SEED, reshuffle_each_iteration=True
        )
    dataset = dataset.map(
        lambda path, label: _decode_image(path, label, training),
        num_parallel_calls=tf.data.AUTOTUNE,
    )
    return dataset.batch(batch_size).prefetch(tf.data.AUTOTUNE)


def load_splits(data_dir, batch_size=BATCH_SIZE):
    paths, labels, class_names = discover_images(data_dir)
    train_paths, val_paths, train_labels, val_labels = train_test_split(
        paths,
        labels,
        test_size=VALIDATION_SPLIT,
        random_state=RANDOM_SEED,
        stratify=labels,
    )
    train_ds = make_dataset(train_paths, train_labels, True, batch_size)
    val_ds = make_dataset(val_paths, val_labels, False, batch_size)
    return train_ds, val_ds, class_names, (val_paths, val_labels)
