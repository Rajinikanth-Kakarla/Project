"""Convert MediaPipe hand landmarks into stable numeric feature vectors."""
import numpy as np

from src.config import FEATURES_PER_FRAME, LANDMARKS_PER_HAND, NUM_HANDS


def _normalize_hand(landmarks):
    """Normalize 21 xyz points relative to wrist and hand scale."""
    points = np.asarray(
        [[point.x, point.y, point.z] for point in landmarks], dtype=np.float32
    )
    points = points - points[0:1]
    scale = float(np.max(np.linalg.norm(points[:, :2], axis=1)))
    if scale > 1e-6:
        points = points / scale
    return points.reshape(-1)


def extract_frame_features(hand_landmarks, handedness):
    """Return a fixed 126-value vector ordered by anatomical side."""
    features = np.zeros((NUM_HANDS, LANDMARKS_PER_HAND * 3), dtype=np.float32)
    for landmarks, categories in zip(hand_landmarks, handedness):
        side = categories[0].category_name.lower() if categories else ""
        slot = 0 if side == "left" else 1
        features[slot] = _normalize_hand(landmarks)
    return features.reshape(FEATURES_PER_FRAME)


def fit_sequence(frames, sequence_length):
    """Pad or uniformly sample frame features to a fixed sequence length."""
    frames = np.asarray(frames, dtype=np.float32)
    if frames.ndim != 2 or frames.shape[1] != FEATURES_PER_FRAME:
        raise ValueError(f"Expected [frames, {FEATURES_PER_FRAME}] feature array.")
    if len(frames) == 0:
        return np.zeros((sequence_length, FEATURES_PER_FRAME), dtype=np.float32)
    if len(frames) >= sequence_length:
        indices = np.linspace(0, len(frames) - 1, sequence_length).astype(int)
        return frames[indices]
    padded = np.zeros((sequence_length, FEATURES_PER_FRAME), dtype=np.float32)
    padded[:len(frames)] = frames
    return padded
