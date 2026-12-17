"""Dataset discovery, stratified splitting, and input-pipeline creation."""
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split

from src.config import BATCH_SIZE, IMAGE_SIZE, RANDOM_SEED, VALIDATION_SPLIT


def discover_images(data_dir):
    """Return image paths, numeric labels, and stable class-folder names."""
    root = Path(data_dir)
    if not root.is_dir():
        raise FileNotFoundError(
            f"Dataset directory not found: {root}\n"
            "See README.md for the expected GTSRB folder layout."
        )

    # GTSRB class folders are numeric IDs; sort numerically rather than lexically.
    class_dirs = [path for path in root.iterdir() if path.is_dir()]
    try:
        class_dirs.sort(key=lambda path: int(path.name))
    except ValueError as error:
        raise ValueError("Every class folder must be named with its numeric class ID.") from error

    class_ids = [int(path.name) for path in class_dirs]
    if class_ids != list(range(43)):
        raise ValueError(
            "Expected class directories named 0 through 42 (43 total); "
            f"found: {class_ids}"
        )

    extensions = {".png", ".jpg", ".jpeg", ".ppm", ".bmp"}
    paths, labels = [], []
    for class_dir in class_dirs:
        label = int(class_dir.name)
        images = sorted(
            path for path in class_dir.rglob("*")
            if path.is_file() and path.suffix.lower() in extensions
        )
        if not images:
            raise ValueError(f"No supported images found in {class_dir}")
        paths.extend(str(path) for path in images)
        labels.extend([label] * len(images))

    return np.asarray(paths), np.asarray(labels, dtype=np.int32), [str(i) for i in range(43)]


def _decode_image(path, label):
    """Decode PPM/JPEG/PNG images and resize to the network input shape."""
    image_bytes = tf.io.read_file(path)
    image = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
    image.set_shape([None, None, 3])
    image = tf.image.resize(image, IMAGE_SIZE, antialias=True)
    return tf.cast(image, tf.float32), label


def _augment_image(image, label):
    """Apply mild image augmentation to training examples only."""
    image = tf.image.random_brightness(image, max_delta=18.0)
    image = tf.image.random_contrast(image, lower=0.85, upper=1.15)
    image = tf.clip_by_value(image, 0.0, 255.0)
    return image, label


def make_dataset(paths, labels, training=False, batch_size=BATCH_SIZE):
    dataset = tf.data.Dataset.from_tensor_slices((paths, labels))
    if training:
        dataset = dataset.shuffle(
            buffer_size=len(paths), seed=RANDOM_SEED, reshuffle_each_iteration=True
        )
    dataset = dataset.map(_decode_image, num_parallel_calls=tf.data.AUTOTUNE)
    if training:
        dataset = dataset.map(_augment_image, num_parallel_calls=tf.data.AUTOTUNE)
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
