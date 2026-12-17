# Traffic Sign Recognition

An intermediate-to-advanced traffic-sign image-classification project using TensorFlow/Keras and the German Traffic Sign Recognition Benchmark (GTSRB). It uses MobileNetV2 transfer learning, a training-only augmentation pipeline, optional fine-tuning, and class-wise evaluation.

> Educational image-classification project only. It is not a certified driving or road-safety system. Never rely on its predictions for real driving decisions.

## Capabilities

- Discovers and validates all 43 numeric GTSRB class folders.
- Creates a stratified training/validation split.
- Decodes PPM, PNG, JPEG, and BMP images and resizes them consistently.
- Applies brightness and contrast augmentation to training data only.
- Uses an ImageNet-pretrained MobileNetV2 backbone.
- Optionally fine-tunes the upper backbone layers with a lower learning rate.
- Uses early stopping, learning-rate reduction, and best-checkpoint saving.
- Reports accuracy, macro F1, precision/recall per class, and a confusion matrix.
- Predicts the top five classes for a single image.

## Dataset setup

Download the GTSRB training images and extract them into the following layout:

```text
data/
└── raw/
    └── GTSRB/
        └── train/
            ├── 0/
            │   └── *.ppm
            ├── 1/
            │   └── *.ppm
            └── ... 42/
```

The class directories must be named with the numeric IDs `0` through `42`. Each folder should contain images belonging to that class. The loader checks all 43 folders and fails with a helpful message if the layout is incorrect.

Dataset: [German Traffic Sign Recognition Benchmark (GTSRB)](https://benchmark.ini.rub.de/gtsrb_dataset.html). Please follow the dataset's terms of use.

## Install

The TensorFlow dependency is intentionally unpinned so pip installs the latest stable release compatible with your Python and platform. The official TensorFlow installation guide lists supported Python versions and platform-specific GPU setup.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

For GPU setup, follow the official [TensorFlow pip installation guide](https://www.tensorflow.org/install/pip). GPU support differs by operating system; Linux and WSL2 have a different setup from native Windows.

## Train

Run from this project directory:

```bash
python train.py --data-dir data/raw/GTSRB/train
```

Enable fine-tuning of the upper MobileNetV2 layers:

```bash
python train.py --data-dir data/raw/GTSRB/train --epochs 12 --batch-size 32 --fine-tune
```

Training first freezes the pretrained feature extractor and learns the classification head. With `--fine-tune`, the upper part of the backbone is unfrozen and trained at a smaller learning rate.

The best checkpoint is saved to `models/traffic_sign_classifier.keras`, and its class mapping is saved to `models/class_names.json`.

## Evaluate

```bash
python evaluate.py --data-dir data/raw/GTSRB/train
```

Evaluation uses the held-out validation split and prints accuracy, macro F1, and a per-class classification report. It also saves `outputs/confusion_matrix.png`.

For benchmark reporting, keep an independent labeled test set untouched until final evaluation. Do not use test labels for training, hyperparameter selection, or early stopping.

## Predict

```bash
python predict.py --image path/to/traffic_sign.ppm
```

The script displays the top five class IDs and softmax scores. These scores are model confidence estimates, not calibrated probabilities or guarantees of correctness.

## Project structure

```text
Traffic_Sign_Recognition/
├── data/raw/                 # Downloaded data (not committed)
├── models/                   # Saved Keras model and class mapping
├── outputs/                  # Evaluation plots
├── src/
│   ├── config.py             # Central configuration
│   ├── data.py               # Discovery, splitting, tf.data pipeline
│   ├── model.py              # MobileNetV2 and fine-tuning
│   ├── metrics.py            # Reports and confusion matrix
│   └── inference.py          # Model loading and prediction
├── train.py
├── evaluate.py
├── predict.py
├── requirements.txt
└── README.md
```

## Model design

- Backbone: MobileNetV2 pretrained on ImageNet, with `include_top=False`.
- Input: 160 × 160 RGB images.
- Input scaling: embedded in the model to map pixels from [0, 255] to [-1, 1].
- Classification head: global average pooling, dropout, and a 43-class softmax layer.
- Optimization: Adam with sparse categorical cross-entropy.
- Fine-tuning: optional unfreezing of upper backbone layers with a lower learning rate; Batch Normalization layers remain frozen.

## Reproducibility and limitations

- A fixed random seed is used for the split and model initialization.
- The first model build downloads MobileNetV2 ImageNet weights.
- Runtime and accuracy depend on hardware, dataset quality, augmentation, and hyperparameters.
- The validation split is used for model selection; it is not an independent benchmark test.
- Real-world signs can differ in viewpoint, lighting, occlusion, motion blur, and geographic conventions.

## References

- [GTSRB benchmark](https://benchmark.ini.rub.de/gtsrb_dataset.html)
- [TensorFlow installation](https://www.tensorflow.org/install/pip)
- [Keras transfer learning and fine-tuning](https://keras.io/guides/transfer_learning/)
