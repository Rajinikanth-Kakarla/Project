"""Transfer-learning model builder based on MobileNetV2."""
import tensorflow as tf
from tensorflow.keras import layers

from src.config import IMAGE_SIZE, NUM_CLASSES


def build_model(num_classes=NUM_CLASSES):
    inputs = layers.Input(shape=(*IMAGE_SIZE, 3), name="image")

    # Training images are resized to 160x160 in data.py. MobileNetV2 expects
    # values scaled to [-1, 1], so Rescaling is part of the saved model.
    x = layers.Rescaling(scale=1.0 / 127.5, offset=-1.0, name="mobilenet_scaling")(inputs)
    backbone = tf.keras.applications.MobileNetV2(
        input_shape=(*IMAGE_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    backbone.trainable = False
    x = backbone(x, training=False)
    x = layers.GlobalAveragePooling2D(name="global_average_pooling")(x)
    x = layers.Dropout(0.3, name="dropout")(x)
    outputs = layers.Dense(num_classes, activation="softmax", name="class_probabilities")(x)

    model = tf.keras.Model(inputs, outputs, name="traffic_sign_mobilenetv2")
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model, backbone


def compile_for_fine_tuning(model, backbone, learning_rate=1e-5):
    """Unfreeze the upper backbone layers and compile with a small LR."""
    backbone.trainable = True
    fine_tune_from = int(len(backbone.layers) * 0.7)
    for layer in backbone.layers[:fine_tune_from]:
        layer.trainable = False
    # Keep BatchNorm in inference mode for stable fine-tuning on small batches.
    for layer in backbone.layers:
        if isinstance(layer, layers.BatchNormalization):
            layer.trainable = False

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model
