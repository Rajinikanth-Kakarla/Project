# Sign Language Recognition — Real-Time Gesture Sequences

An advanced, modular gesture-recognition project using MediaPipe Tasks Hand Landmarker and TensorFlow/Keras. MediaPipe extracts hand landmarks from video; a bidirectional LSTM learns a vocabulary from labeled motion sequences captured with a webcam.

> **Scope and accessibility:** This starter recognizes only the gesture classes represented in its training data. It is not a complete sign-language translator. Natural sign languages can use facial expression, body posture, spatial grammar, and context as well as hand movement. Use human confirmation for important communication.

## Architecture

1. Capture short labeled webcam sequences.
2. Detect up to two hands and extract 21 landmarks per hand with MediaPipe.
3. Normalize landmarks relative to the wrist and hand scale.
4. Encode each frame as 126 numeric features (2 hands × 21 points × x/y/z).
5. Train a bidirectional LSTM temporal classifier.
6. Evaluate with accuracy, macro F1, per-class metrics, and a confusion matrix.
7. Run webcam inference with a confidence threshold and temporal smoothing.

## Model asset

Download the official MediaPipe Hand Landmarker `.task` model from the [Hand Landmarker guide](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) and save it to `assets/hand_landmarker.task`. The binary asset is intentionally not stored in this repository.

## Install

Use a Python version supported by current TensorFlow and MediaPipe releases. The dependencies are unpinned so pip resolves the latest compatible stable packages for your platform.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

See the [TensorFlow installation guide](https://www.tensorflow.org/install/pip) for GPU/platform-specific setup and [MediaPipe Python setup](https://developers.google.com/edge/mediapipe/solutions/setup_python) for supported environments. The included MediaPipe Python pipeline defaults to CPU.

## Collect training data

Create at least two gesture classes. Collect many examples across separate recording sessions, variations in speed, camera distance, and lighting.

```bash
python collect_data.py --label hello --samples 40
python collect_data.py --label thanks --samples 40
python collect_data.py --label yes --samples 40
```

Press **SPACE** to record a 30-frame sequence and **Q** to quit. Only landmark features are persisted, not raw video. Obtain consent before recording another person; do not record bystanders.

Data is written to `data/sequences/<label>/*.npz`.

## Train

```bash
python train.py
```

The script validates sequence shapes and class balance, makes a stratified train/validation split, and trains a BiLSTM model. It saves `models/sign_sequence_model.keras`, `models/labels.json`, and a CSV training log.

For a more robust evaluation, record distinct sessions for training and validation. A random sequence split can overestimate performance when neighboring sequences are very similar.

## Evaluate

```bash
python evaluate.py
```

Creates a classification report and `outputs/confusion_matrix.png`.

## Live webcam inference

```bash
python app.py
```

Press **Q** to exit. The app displays the top prediction only when its smoothed confidence passes the configured threshold.

## Project structure

```text
Sign_Language_Recognition/
├── assets/                  # MediaPipe .task model (not committed)
├── data/sequences/          # Captured landmark sequences (not committed)
├── models/                  # Trained Keras model and label map
├── outputs/                 # Evaluation plots
├── src/
│   ├── config.py
│   ├── hand_tracker.py
│   ├── features.py
│   ├── dataset.py
│   ├── model.py
│   ├── inference.py
│   └── metrics.py
├── collect_data.py
├── train.py
├── evaluate.py
├── app.py
└── requirements.txt
```

## Tests

Run the preprocessing unit tests from this directory:

\`\`\`bash
pytest -q
\`\`\`

## Limitations and responsible use

- This is a user-defined gesture classifier, not a general ASL/ISL or other natural sign-language translator.
- Hand-only landmarks omit facial grammar, mouth patterns, torso posture, and signing-space context.
- The model's output scores are not calibrated guarantees.
- Performance depends on vocabulary design, signer diversity, and data quality.
- Do not use this prototype for emergency, medical, legal, or other high-stakes communication.

## References

- [MediaPipe Hand Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)
- [MediaPipe Python setup](https://developers.google.com/edge/mediapipe/solutions/setup_python)
- [TensorFlow installation](https://www.tensorflow.org/install/pip)
- [Keras guides](https://keras.io/guides/)
