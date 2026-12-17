# Sign Language Recognition — Real-Time, Landmark-Based

An advanced, modular gesture-recognition system using **MediaPipe Tasks Hand Landmarker** for hand tracking and **TensorFlow/Keras** for temporal sequence classification. The model learns a vocabulary from labeled sequences recorded with a webcam or imported from structured landmark files.

> **Important scope:** This project recognizes the gesture classes represented in its training data. It is not a complete sign-language translator. Natural sign languages use facial expressions, body posture, grammar, regional variation, and context in addition to hand motion. Do not treat predictions as authoritative communication.

## Architecture

1. **Capture:** Collect a sequence of webcam frames for a user-defined gesture label.
2. **Landmarks:** MediaPipe detects up to two hands and returns 21 normalized landmarks per hand.
3. **Representation:** Each frame is encoded as a fixed-length vector; absent hands are zero-padded.
4. **Temporal model:** A Keras bidirectional LSTM learns motion across a sequence.
5. **Evaluation:** Held-out sequence split, accuracy, macro F1, classification report, and confusion matrix.
6. **Live inference:** Webcam frames are processed continuously, with prediction smoothing and a confidence threshold.

MediaPipe's Hand Landmarker requires a compatible `.task` model asset. Download the official Hand Landmarker model bundle from the [MediaPipe Hand Landmarker guide](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) and save it as `assets/hand_landmarker.task`.

## Environment

Use Python 3.11 or a newer version supported by the current TensorFlow and MediaPipe packages. Install the latest compatible stable packages with:

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

For GPU-specific TensorFlow setup, follow the official [TensorFlow installation guide](https://www.tensorflow.org/install/pip). MediaPipe Tasks uses CPU by default in this Python pipeline; GPU delegates are hardware/platform dependent.

## Collect your own gesture data

Create a vocabulary with meaningful, consistently demonstrated labels. Keep a clear distinction between labels; use multiple sessions, different lighting, backgrounds, and users where appropriate.

```bash
python collect_data.py --label hello --samples 40
python collect_data.py --label thanks --samples 40
python collect_data.py --label yes --samples 40
```

Press **SPACE** to record a sequence and **Q** to stop. Each sequence is saved as a compressed `.npz` file under `data/sequences/<label>/`. Avoid recording bystanders or collecting identifiable footage without their permission. The pipeline stores landmark arrays, not raw webcam video.

## Train

```bash
python train.py
```

Training validates the folder structure, splits sequences into training and validation sets, fits a bidirectional LSTM, and saves:
- `models/sign_sequence_model.keras`
- `models/labels.json`

For reliable evaluation, capture independent sessions for validation instead of near-duplicate sequences from one short recording session. This starter uses a stratified random sequence split; it is not a person-independent benchmark.

## Evaluate

```bash
python evaluate.py
```

Outputs accuracy, macro F1, per-class precision/recall, and `outputs/confusion_matrix.png`.

## Run real-time recognition

```bash
python app.py
```

The webcam preview overlays the current predicted label, confidence, and smoothed prediction. Press **Q** to quit. A class is shown only when its confidence reaches the configured threshold.

## Add custom data / dataset schema

Each sample is a sequence array with shape:

```text
(sequence_length, 126)
```

126 features = 2 hands × 21 landmarks × (x, y, z). Each landmark is normalized relative to the wrist and scaled by the hand's maximum wrist distance, reducing dependence on camera position and hand size. Missing hands are zero-filled.

The folder layout is:

```text
data/sequences/
├── hello/
│   ├── sample_0001.npz
│   └── ...
└── thanks/
    └── ...
```

Each `.npz` contains a single `sequence` array. Use the provided collector so the feature format remains consistent.

## Repository structure

```text
Sign_Language_Recognition/
├── assets/                  # Downloaded MediaPipe task model (not committed)
├── data/sequences/          # Collected landmark sequences (not committed)
├── models/                  # Trained Keras model and labels
├── outputs/                 # Evaluation charts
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

## Responsible use and limitations

- Train only on a vocabulary you are authorized and able to label accurately.
- The included pipeline is a gesture recognizer, not a universal ASL/ISL/BISINDO/etc. translator.
- Hand-only landmarks omit important linguistic signals such as facial expression, mouth patterns, torso posture, and spatial grammar.
- Accuracy depends on class balance, capture quality, signer diversity, and evaluation design.
- Predictions can be wrong. Provide a way for a human user to confirm or correct output before it is used.
- Do not use this prototype for emergency, medical, legal, or other high-stakes communication.

## References

- [MediaPipe Hand Landmarker — Python](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)
- [MediaPipe Python setup](https://developers.google.com/edge/mediapipe/solutions/setup_python)
- [TensorFlow installation](https://www.tensorflow.org/install/pip)
- [Keras guides](https://keras.io/guides/)
