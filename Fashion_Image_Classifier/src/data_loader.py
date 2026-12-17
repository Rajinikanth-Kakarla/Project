"""Load and prepare the built-in Fashion-MNIST dataset."""
import tensorflow as tf

from src.config import IMAGE_HEIGHT, IMAGE_WIDTH, RANDOM_SEED


def prepare_images(images):
    """Normalize images and add the grayscale channel dimension."""
    images = tf.cast(images, tf.float32) / 255.0
    return tf.expand_dims(images, axis=-1)


def load_dataset():
    """Return preprocessed training and test data from Fashion-MNIST."""
    (x_train, y_train), (x_test, y_test) = (
        tf.keras.datasets.fashion_mnist.load_data()
    )

    x_train = prepare_images(x_train)
    x_test = prepare_images(x_test)

    # Keep labels as integer class IDs; sparse categorical cross-entropy
    # handles this format directly.
    train_data = tf.data.Dataset.from_tensor_slices((x_train, y_train))
    train_data = train_data.shuffle(
        buffer_size=len(x_train), seed=RANDOM_SEED
    )
    train_data = train_data.batch(64).prefetch(tf.data.AUTOTUNE)

    test_data = tf.data.Dataset.from_tensor_slices((x_test, y_test))
    test_data = test_data.batch(64).prefetch(tf.data.AUTOTUNE)

    return train_data, test_data, (x_train, y_train), (x_test, y_test)
