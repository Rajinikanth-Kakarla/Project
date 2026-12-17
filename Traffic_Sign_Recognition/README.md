# Traffic Sign Recognition

An intermediate-to-advanced traffic sign image-classification project using TensorFlow/Keras and the German Traffic Sign Recognition Benchmark (GTSRB). The pipeline uses transfer learning with MobileNetV2, fine-tuning, data augmentation, and detailed test metrics.

> This is an image-classification learning project, not a certified safety system. Do not use its predictions to make real driving decisions.

## Features

- Loads GTSRB images from class-organized folders.
- Creates stratified training and validation splits.
- Resizes images and applies MobileNetV2 preprocessing.
- Uses augmentation and transfer learning, then optional fine-tuning.
- Saves the best model in the native `.keras` format.
- Reports accuracy, macro F1, per-class precision/recall, and a confusion matrix.
- Supports prediction on a single image.

## Dataset setup

Use the GTSRB training images. After extraction, arrange them like this:

```text
data/
└── raw/
    └── GTSRB/
        └── train/
            ├── 00000/
            │   ├── *.ppm
            ├── 00001/
            │   ├── *.ppm
            └── ... 00042/
```

Each class folder must contain images for that class. The loader discovers folders automatically and creates a stratified split. Keep the dataset out of Git; see `.gitignore`.

Dataset information: [German Traffic Sign Recognition Benchmark (GTSRB)](https://benchmark.ini.rub.de/gtsrb_dataset.html). GTSRB contains 43 traffic-sign classes. Download and use the dataset in accordance with its terms.

## Install

TensorFlow's official pip guide describes the latest stable package and platform-specific GPU setup. This project uses an unpinned TensorFlow dependency so pip resolves the newest compatible stable version for the selected Python version and platform.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

For NVIDIA GPU support on supported Linux/WSL2 platforms, consult the official TensorFlow installation documentation before installing GPU extras.

## Train

From this project directory:

```bash
python train.py --data-dir data/raw/GTSRB/train
```

Optional settings:

```bash
python train.py --data-dir data/raw/GTSRB/train --epochs 12 --batch-size 32 --fine-tune
```

Training first freezes the MobileNetV2 feature extractor and trains a small classification head. With `--fine-tune`, it then unfreezes only the upper portion of the backbone and continues at a lower learning rate.

The best validation checkpoint is saved to `models/traffic_sign_classifier.keras`. Class names and indices are saved alongside it in `models/class_names.json`.

## Evaluate

```bash
python evaluate.py --data-dir data/raw/GTSRB/train
```

Evaluation uses the held-out validation split from the dataset directory. It prints accuracy, macro F1, a classification report, and writes a confusion matrix image to `outputs/confusion_matrix.png`.

For a formal benchmark, create an independent test directory and evaluate it only once after model selection. Do not use benchmark test labels during training or model selection.

## Predict one image

```bash
python predict.py --image path/to/traffic_sign.ppm
```

Example output:

```text
Predicted class: 14
Confidence: 98.4%
```

Confidence is the model's softmax score, not a guarantee that a prediction is correct.

## Project structure

```text
Traffic_Sign_Recognition/
├── data/raw/GTSRB/train/       # Downloaded data (not committed)
├── models/                     # Saved model and class mapping
├── outputs/                    # Evaluation plots
├── src/
│   ├── config.py
│   ├── data.py
│   ├── model.py
│   ├── metrics.py
│   └── inference.py
├── train.py
├── evaluate.py
├── predict.py
├── requirements.txt
└── README.md
```

## Model design

- Backbone: MobileNetV2 pretrained on ImageNet, with `include_top=False`.
- Input: 160 × 160 RGB.
- Head: global average pooling, dropout, dense 43-class softmax.
- Training: Adam, sparse categorical cross-entropy, early stopping and best-checkpoint saving.
- Fine-tuning: optional unfreezing of upper backbone layers with a smaller learning rate.

The GTSRB images vary in dimensions and lighting; the pipeline resizes consistently and uses light geometric/photometric augmentation. Augmentation is applied only to the training pipeline.

## Reproducibility and limitations

- Set the seed in `src/config.py` for repeatable split and initialization.
- The first run downloads MobileNetV2 ImageNet weights.
- Training time and achievable accuracy depend on hardware, image resolution, data quality, and hyperparameters.
- Validation metrics are estimates. They do not establish suitability for road use.
- This starter expects class folders named with their integer class IDs (for example, `00000` through `00042`).

## References

- [GTSRB dataset](https://benchmark.ini.rub.de/gtsrb_dataset.html)
- [TensorFlow installation](https://www.tensorflow.org/install/pip)
- [Keras transfer learning and fine-tuning](https://keras.io/guides/transfer_learning/)
