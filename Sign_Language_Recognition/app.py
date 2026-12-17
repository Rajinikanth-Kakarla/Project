"""Real-time webcam gesture recognition with temporal smoothing."""
from collections import deque
import time

import cv2
import numpy as np

from src.config import (
    CAMERA_INDEX, CONFIDENCE_THRESHOLD, HAND_MODEL_PATH, SEQUENCE_LENGTH,
    SMOOTHING_WINDOW,
)
from src.features import extract_frame_features
from src.hand_tracker import HandTracker
from src.inference import load_model_artifacts, predict_sequence


def main():
    model, labels = load_model_artifacts()
    camera = cv2.VideoCapture(CAMERA_INDEX)
    if not camera.isOpened():
        raise RuntimeError("Could not open webcam. Check camera permissions.")

    history = deque(maxlen=SEQUENCE_LENGTH)
    recent_predictions = deque(maxlen=SMOOTHING_WINDOW)
    frame_id = 0
    try:
        with HandTracker(HAND_MODEL_PATH) as tracker:
            while True:
                ok, frame = camera.read()
                if not ok:
                    break
                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = tracker.detect(rgb, int(time.monotonic() * 1000))
                if result.hand_landmarks:
                    features = extract_frame_features(result.hand_landmarks, result.handedness)
                else:
                    features = np.zeros(126, dtype=np.float32)
                history.append(features)
                frame_id += 1

                text = "Show a trained gesture"
                if len(history) == SEQUENCE_LENGTH:
                    ranked = predict_sequence(model, labels, list(history))
                    label, confidence = ranked[0]
                    recent_predictions.append((label, confidence))
                    stable_label = max(set(p[0] for p in recent_predictions),
                                       key=lambda value: sum(p[1] for p in recent_predictions if p[0] == value))
                    stable_scores = [p[1] for p in recent_predictions if p[0] == stable_label]
                    stable_confidence = float(np.mean(stable_scores))
                    if stable_confidence >= CONFIDENCE_THRESHOLD:
                        text = f"{stable_label} ({stable_confidence:.0%})"
                    else:
                        text = "Uncertain — try again"

                cv2.putText(frame, text, (16, 40), cv2.FONT_HERSHEY_SIMPLEX,
                            0.9, (40, 220, 40), 2, cv2.LINE_AA)
                cv2.putText(frame, "Q: quit", (16, frame.shape[0] - 18),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (230, 230, 230), 1)
                cv2.imshow("Sign Language Gesture Recognition", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
