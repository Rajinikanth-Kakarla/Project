"""Central project configuration."""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = ROOT_DIR / "data" / "raw" / "GTSRB" / "train"
MODEL_DIR = ROOT_DIR / "models"
MODEL_PATH = MODEL_DIR / "traffic_sign_classifier.keras"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.json"
OUTPUT_DIR = ROOT_DIR / "outputs"

IMAGE_SIZE = (160, 160)
BATCH_SIZE = 32
VALIDATION_SPLIT = 0.2
RANDOM_SEED = 42
NUM_CLASSES = 43
INITIAL_EPOCHS = 12
FINE_TUNE_EPOCHS = 5
LEARNING_RATE = 1e-3
FINE_TUNE_LEARNING_RATE = 1e-5
AUTOTUNE = -1  # tf.data.AUTOTUNE is used in data.py
