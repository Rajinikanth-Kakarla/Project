"""Load and prepare Fashion-MNIST with a separate validation split."""
import tensorflow as tf

from src.config import BATCH_SIZE, RANDOM_SEED, VALIDATION_SPLIT


def prepare_images(images):
    """Scale pixels to [0, 1] and add the grayscale channel dimension."""
    images = tf.cast(images, tf.float32) / 255.0
    return tf.expand_dims(images, axis=-1)


def load_dataset():
    """Return train, validation, and test datasets.

    Validation is carved from the original training split. The official test
    split is kept separate and is only used by evaluate.py.
    """
    (x_train, y_train), (x_test, y_test) = (
        tf.keras.datasets.fashion_mnist.load_data()
    )

    x_train = prepare_images(x_train)
    x_test = prepare_images(x_test)

    validation_size = int(len(x_train) * VALIDATION_SPLIT)
    x_validation = x_train[:validation_size]
    y_validation = y_train[:validation_size]
    x_training = x_train[validation_size:]
    y_training = y_train[validation_size:]

    train_data = tf.data.Dataset.from_tensor_slices(
        (x_training, y_training)
    )
    train_data = train_data.shuffle(
        buffer_size=len(x_training), seed=RANDOM_SEED
    )
    train_data = train_data.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

    validation_data = tf.data.Dataset.from_tensor_slices(
        (x_validation, y_validation)
    )
    validation_data = validation_data.batch(BATCH_SIZE).prefetch(
        tf.data.AUTOTUNE
    )

    test_data = tf.data.Dataset.from_tensor_slices((x_test, y_test))
    test_data = test_data.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

    return train_data, validation_data, test_data
