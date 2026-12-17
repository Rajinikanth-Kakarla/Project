"""MediaPipe Tasks wrapper for image and webcam hand landmark extraction."""
from pathlib import Path

import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


class HandTracker:
    def __init__(
        self,
        model_path,
        num_hands=2,
        min_detection=0.5,
        min_presence=0.5,
        min_tracking=0.5,
    ):
        model_path = Path(model_path)
        if not model_path.is_file():
            raise FileNotFoundError(
                f"MediaPipe task model not found: {model_path}\n"
                "Download the Hand Landmarker .task model; see README.md."
            )

        base_options = python.BaseOptions(model_asset_path=str(model_path))
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=num_hands,
            min_hand_detection_confidence=min_detection,
            min_hand_presence_confidence=min_presence,
            min_tracking_confidence=min_tracking,
        )
        self._tracker = vision.HandLandmarker.create_from_options(options)
        self._last_timestamp = -1

    def detect(self, rgb_frame, timestamp_ms):
        # VIDEO mode requires a strictly increasing timestamp per task instance.
        timestamp_ms = max(int(timestamp_ms), self._last_timestamp + 1)
        self._last_timestamp = timestamp_ms
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        return self._tracker.detect_for_video(image, timestamp_ms)

    def close(self):
        self._tracker.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()
