# Fashion Image Classifier

A beginner-friendly image classification project built with TensorFlow and Keras. It trains a small convolutional neural network (CNN) on the built-in Fashion-MNIST dataset and predicts one of ten clothing categories.

## Features

- Downloads Fashion-MNIST automatically through Keras.
- Keeps data loading, model creation, training, and prediction in separate modules.
- Normalizes image pixels and adds the channel dimension in one place.
- Saves the trained model in the native `.keras` format.
- Includes an evaluation script and a single-image prediction script.

## Project structure

```text
Fashion_Image_Classifier/
├── dataset/                 # Optional place for custom images (not required)
│   └── .gitkeep
├── models/                  # Trained model is saved here
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── config.py             # Shared settings and class names
│   ├── data_loader.py        # Fashion-MNIST loading and preprocessing
│   ├── model.py              # CNN architecture
│   └── utils.py              # Reusable image preprocessing
├── train.py                 # Train and save the model
├── evaluate.py              # Evaluate on the test split
├── predict.py               # Predict one image
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.11 or newer (use a Python version supported by the installed TensorFlow release).
- pip.
- Internet access on the first run to download Fashion-MNIST.

Install the current stable TensorFlow release and its dependencies:

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

The TensorFlow dependency is intentionally unpinned so pip installs its latest compatible stable release for your Python and platform. For platform-specific GPU setup, follow the official [TensorFlow installation guide](https://www.tensorflow.org/install/pip).

## Run the project

From inside the `Fashion_Image_Classifier` directory:

```bash
# 1. Train the CNN (downloads Fashion-MNIST automatically)
python train.py

# 2. Evaluate the saved model on the test set
python evaluate.py

# 3. Predict a custom image (replace the path)
python predict.py --image path/to/clothing_image.png
```

The training script saves `models/fashion_mnist.keras`. The first run may take a few minutes, depending on your hardware.

## Dataset

This project uses Fashion-MNIST from `tf.keras.datasets.fashion_mnist`. It contains 28×28 grayscale images in ten categories:

| Label | Category |
|---:|---|
| 0 | T-shirt/top |
| 1 | Trouser |
| 2 | Pullover |
| 3 | Dress |
| 4 | Coat |
| 5 | Sandal |
| 6 | Shirt |
| 7 | Sneaker |
| 8 | Bag |
| 9 | Ankle boot |

The dataset is loaded directly by Keras, so no manual download or directory setup is needed.

## How it works

1. Load the built-in Fashion-MNIST training and test splits.
2. Convert pixel values from integers in [0, 255] to floats in [0, 1].
3. Add a channel dimension so each image has shape 28×28×1.
4. Train a compact CNN with convolution, pooling, dropout, and a softmax output.
5. Evaluate classification accuracy on the held-out test split.
6. Load the saved model to classify a custom grayscale or color image.

## Notes

- A custom image should clearly show one item of clothing. The script resizes it to 28×28 and converts it to grayscale.
- The model is trained on small, centered Fashion-MNIST images. Real-world photos have different backgrounds, lighting, and viewpoints, so predictions on arbitrary photos may be less accurate.
- Model files are generated locally and are excluded from Git by `.gitignore`.

## References

- [Fashion-MNIST dataset](https://github.com/zalandoresearch/fashion-mnist)
- [TensorFlow installation](https://www.tensorflow.org/install/pip)
- [Keras CNN guide](https://keras.io/guides/)
