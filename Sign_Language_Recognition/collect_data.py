"""Capture labeled hand-landmark sequences without storing raw video."""
import argparse
import time

import cv2
import numpy as np

from src.config import DATA_DIR, HAND_MODEL_PATH, SEQUENCE_LENGTH
from src.features import extract_frame_features
from src.hand_tracker import HandTracker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", required=True, help="Gesture label, e.g. hello")
    parser.add_argument("--samples", type=int, default=30)
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()

    label = args.label.strip().lower().replace(" ", "_")
    if not label or args.samples < 2:
        parser.error("Provide a label and at least two samples.")

    output_dir = DATA_DIR / label
    output_dir.mkdir(parents=True, exist_ok=True)
    sequence_number = len(list(output_dir.glob("*.npz")))
    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        raise RuntimeError("Could not open camera. Check camera permissions or --camera index.")

    captured = 0
    sequence = []
    recording = False
    try:
        with HandTracker(HAND_MODEL_PATH) as tracker:
            print("Press SPACE to record a sequence; Q to quit.")
            while captured < args.samples:
                ok, frame = camera.read()
                if not ok:
                    raise RuntimeError("Camera frame could not be read.")
                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = tracker.detect(rgb, int(time.monotonic() * 1000))

                if result.hand_landmarks:
                    features = extract_frame_features(
                        result.hand_landmarks, result.handedness
                    )
                else:
                    features = np.zeros(126, dtype=np.float32)

                if recording:
                    sequence.append(features)
                    cv2.putText(
                        frame, f"Recording {len(sequence)}/{SEQUENCE_LENGTH}",
                        (12, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (40, 220, 40), 2
                    )
                    if len(sequence) >= SEQUENCE_LENGTH:
                        file_path = output_dir / f"sample_{sequence_number:05d}.npz"
                        np.savez_compressed(
                            file_path, sequence=np.asarray(sequence, dtype=np.float32)
                        )
                        sequence_number += 1
                        captured += 1
                        sequence = []
                        recording = False
                        print(f"Saved {captured}/{args.samples}: {file_path.name}")
                else:
                    cv2.putText(
                        frame, f"{label} | {captured}/{args.samples} | SPACE to record",
                        (12, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (240, 240, 240), 2
                    )

                cv2.imshow("Sign sequence collector", frame)
                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    break
                if key == ord(" ") and not recording:
                    sequence = []
                    recording = True
    finally:
        camera.release()
        cv2.destroyAllWindows()

    print(f"Captured {captured} sequences for '{label}'.")


if __name__ == "__main__":
    main()
