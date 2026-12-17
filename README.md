# Machine Learning & AI Projects

A collection of independent machine-learning, deep-learning, computer-vision, and natural-language-processing projects. Each project lives in its own directory and includes its own source code, dependencies, dataset instructions, and project-specific README.

The repository is organized as a learning and experimentation portfolio. It does **not** have one shared Python environment or one root-level training command: install dependencies and run commands from the individual project directory.

## Project index

| Project | Area | Main technologies | What it does |
|---|---|---|---|
| [Brain MRI Image Classification](Brain_MRI_Image_Classification/README.md) | Medical-image research / computer vision | PyTorch, TorchVision, timm, MONAI, EfficientNet-B0 | Classifies MRI images into four dataset labels and includes a desktop GUI and optional Grad-CAM visualization. |
| [Fashion Image Classifier](Fashion_Image_Classifier/README.md) | Image classification | TensorFlow, Keras, CNN | Trains a CNN on Fashion-MNIST to classify ten clothing categories. |
| [Handwritten Digit Recognition](Handwritten_Digit_Recognition/README.md) | Computer vision | PyTorch, TorchVision, CNN, Tkinter | Recognizes digits 0–9 from the MNIST dataset through a drawing application. |
| [Sentiment Analysis](Sentiment_Analysis/README.md) | Natural-language processing | PyTorch, BiLSTM, IMDb | Classifies English movie reviews as positive or negative, with GUI and command-line workflows. |
| [Sign Language Recognition](Sign_Language_Recognition/README.md) | Real-time gesture recognition | MediaPipe Tasks, TensorFlow/Keras, BiLSTM, OpenCV | Extracts hand landmarks and classifies user-collected gesture sequences from webcam video. |
| [Traffic Sign Recognition](Traffic_Sign_Recognition/README.md) | Computer vision | TensorFlow, Keras, MobileNetV2, GTSRB | Classifies images into 43 German traffic-sign categories using transfer learning. |

## Repository layout

```text
Project/
├── Brain_MRI_Image_Classification/
├── Fashion_Image_Classifier/
├── Handwritten_Digit_Recognition/
├── Sentiment_Analysis/
├── Sign_Language_Recognition/
├── Traffic_Sign_Recognition/
└── README.md
```

Each subdirectory contains its own implementation and detailed instructions. Refer to that project's README for its complete file tree, supported dataset layout, training options, evaluation workflow, and troubleshooting.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Rajinikanth-Kakarla/Project.git
cd Project
```

### 2. Choose one project

For example, to run the Fashion Image Classifier:

```bash
cd Fashion_Image_Classifier
```

### 3. Create an isolated environment

Use a separate virtual environment for each project because the projects use different frameworks and dependency versions.

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install that project's dependencies

Run from inside the selected project directory:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Some projects need platform-specific setup, especially PyTorch/CUDA or TensorFlow GPU support. Follow the instructions in the relevant project README and the framework's official installation guide.

### 5. Follow the project-specific workflow

| Project | Typical first steps |
|---|---|
| Brain MRI Image Classification | Download and arrange the MRI dataset, run `python preprocess.py`, then `python train.py`. |
| Fashion Image Classifier | Run `python train.py`; Fashion-MNIST is loaded through Keras. |
| Handwritten Digit Recognition | Run `python train.py`, then `python test.py` and `python gui.py`. |
| Sentiment Analysis | Run `python train.py`, then `python test.py` and `python gui.py`. |
| Sign Language Recognition | Add the MediaPipe Hand Landmarker task asset, collect gesture sequences, run `python train.py`, then `python app.py`. |
| Traffic Sign Recognition | Download and arrange GTSRB data, then run `python train.py --data-dir data/raw/GTSRB/train`. |

These are project-specific commands, not commands to run from the repository root. Some workflows require a dataset, model asset, or trained checkpoint before later steps will work. Check the individual README first.

## Datasets and generated files

- Some projects download public datasets automatically on first use (for example, Fashion-MNIST and MNIST).
- Other projects require manual dataset downloads or a separately downloaded model asset. Their READMEs describe the expected directory layout.
- Large datasets, local recordings, generated model checkpoints, logs, and evaluation outputs are generally kept out of Git to avoid committing large or sensitive files. Check each project's `.gitignore`.
- The Handwritten Digit Recognition folder currently includes a model checkpoint; other project model directories may contain only placeholder files until you train locally.
- Review each dataset's license and terms before reuse or redistribution. Dataset availability does not automatically grant permission for every use.

## Project notes and responsible use

- **Brain MRI Image Classification:** Educational experimentation only. It is not a medical device and must not be used to diagnose, rule out, or guide treatment of a medical condition. Its README notes limitations in the source dataset, including possible overlap between published splits.
- **Sign Language Recognition:** The current implementation recognizes a user-defined set of hand gestures from landmark sequences. It is not a complete translator for ASL, ISL, or any other natural sign language; facial expression, body posture, signing space, and linguistic context are not fully represented.
- **Traffic Sign Recognition:** A benchmark-oriented image classifier, not a certified vehicle or road-safety system. Do not rely on its predictions for real driving decisions.
- **All projects:** Reported model scores depend on data quality, split design, hardware, and training configuration. A model confidence score is not a guarantee that a prediction is correct.

## Development and testing

- Keep project dependencies isolated; do not install every project's requirements into one environment.
- Run each project's tests and evaluation scripts from that project's directory.
- Add datasets, downloaded model assets, and generated artifacts only when their licenses and repository size make that appropriate.
- Prefer reproducible splits, fixed random seeds where supported, clear evaluation metrics, and documented limitations.
- When contributing, include setup steps and update the relevant project README whenever its commands, dependencies, or dataset structure change.

## Framework documentation

- [TensorFlow](https://www.tensorflow.org/learn)
- [Keras](https://keras.io/guides/)
- [PyTorch](https://pytorch.org/docs/stable/index.html)
- [TorchVision](https://pytorch.org/vision/stable/index.html)
- [MediaPipe Tasks](https://developers.google.com/edge/mediapipe/solutions/guide)

## Maintainer

Maintained by [Rajinikanth Kakarla](https://github.com/Rajinikanth-Kakarla).

For project-specific setup, usage, and limitations, open the README linked in the project index above.
