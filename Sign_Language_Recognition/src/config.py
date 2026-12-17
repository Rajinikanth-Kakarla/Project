"""Central configuration for capture, training, and inference."""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT_DIR / "assets"
HAND_MODEL_PATH = ASSET_DIR / "hand_landmarker.task"
DATA_DIR = ROOT_DIR / "data" / "sequences"
MODEL_DIR = ROOT_DIR / "models"
MODEL_PATH = MODEL_DIR / "sign_sequence_model.keras"
LABELS_PATH = MODEL_DIR / "labels.json"
OUTPUT_DIR = ROOT_DIR / "outputs"

SEQUENCE_LENGTH = 30
NUM_HANDS = 2
LANDMARKS_PER_HAND = 21
COORDINATES_PER_LANDMARK = 3
FEATURES_PER_FRAME = NUM_HANDS * LANDMARKS_PER_HAND * COORDINATES_PER_LANDMARK
BATCH_SIZE = 32
EPOCHS = 45
VALIDATION_SPLIT = 0.2
RANDOM_SEED = 42
CONFIDENCE_THRESHOLD = 0.70
SMOOTHING_WINDOW = 7
CAMERA_INDEX = 0
