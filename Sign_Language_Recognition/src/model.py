"""Temporal gesture classifier built with a bidirectional LSTM."""
import tensorflow as tf
from tensorflow.keras import layers

from src.config import FEATURES_PER_FRAME, SEQUENCE_LENGTH


def build_model(num_classes):
    inputs = layers.Input(shape=(SEQUENCE_LENGTH, FEATURES_PER_FRAME), name="landmark_sequence")
    x = layers.Masking(mask_value=0.0)(inputs)
    x = layers.Bidirectional(layers.LSTM(128, return_sequences=True, dropout=0.2))(x)
    x = layers.Bidirectional(layers.LSTM(64, dropout=0.2))(x)
    x = layers.Dense(128, activation="gelu")(x)
    x = layers.Dropout(0.35)(x)
    outputs = layers.Dense(num_classes, activation="softmax", name="gesture_probabilities")(x)

    model = tf.keras.Model(inputs, outputs, name="sign_language_sequence_classifier")
    model.compile(
        optimizer=tf.keras.optimizers.AdamW(learning_rate=3e-4, weight_decay=1e-4),
        loss=tf.keras.losses.SparseCategoricalCrossentropy(),
        metrics=["accuracy"],
    )
    return model
