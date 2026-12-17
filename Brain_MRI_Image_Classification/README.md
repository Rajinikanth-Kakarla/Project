# Brain MRI Image Classification

An educational four-class brain MRI image-classification project built with PyTorch, TorchVision, timm, and MONAI. It fine-tunes an ImageNet-pretrained EfficientNet-B0 and includes a Tkinter desktop interface, evaluation metrics, TensorBoard logs, and optional Grad-CAM visual explanations.

> IMPORTANT: This is a learning project, not a medical device. It must not be used to diagnose, exclude, or guide treatment of any medical condition. A model confidence score is not a measure of clinical certainty.

## Classes

- Glioma
- Meningioma
- No tumor
- Pituitary tumor

The dataset is the public Brain Tumor MRI Dataset originally published on Kaggle by Masoud Nickparvar. It has four class folders in Training and Testing splits. See the original dataset source and its current license terms before reuse:
https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset

The published dataset has known limitations, including possible duplicate images across splits. Test metrics may therefore be optimistic and must not be interpreted as evidence of clinical performance.

## Project structure

    Brain_MRI_Image_Classification/
    ├── model.py
    ├── data.py
    ├── preprocess.py
    ├── train.py
    ├── test.py
    ├── predict.py
    ├── explain.py
    ├── gui.py
    ├── requirements.txt
    ├── .gitignore
    ├── dataset/
    │   └── .gitkeep
    └── models/
        └── .gitkeep

## Verified package baseline

Versions below were checked against package release information on 17 December 2026. Python 3.13 is recommended because it is supported by the selected MONAI release and the Windows wheels in this stack. Python 3.15 is newer, but it is not the best compatibility target for this particular dependency combination.

| Component | Version |
|---|---:|
| Python | 3.13.x |
| PyTorch | 2.15.0 |
| TorchVision | 0.29.2 |
| timm | 1.0.32 |
| MONAI | 1.6.2 |
| NumPy | 2.5.5 |
| Pillow | 13.0.0 |
| scikit-learn | 1.10.0 |
| grad-cam | 1.5.7 |
| TensorBoard | 2.22.0 |

PyTorch and TorchVision must be installed as a compatible pair. For a CUDA GPU, use the PyTorch installation selector to choose the correct CUDA wheel for your system:
https://pytorch.org/get-started/locally/

For CPU-only systems, select the CPU build there.

## 1. Download and arrange the dataset

Download and extract the dataset from the Kaggle page linked above. Do not upload the image dataset to this GitHub repository.

Arrange the extracted folders as follows:

    dataset/
    ├── Training/
    │   ├── glioma/
    │   ├── meningioma/
    │   ├── notumor/
    │   └── pituitary/
    └── Testing/
        ├── glioma/
        ├── meningioma/
        ├── notumor/
        └── pituitary/

Folder names must match exactly. The project creates a stratified validation split from Training; Testing is reserved for the final evaluation step.

## 2. Create the virtual environment (Windows PowerShell)

Run these commands from the project folder:

    py -3.13 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip

Install the matching PyTorch and TorchVision build using the official selector linked above. Then install the remaining project requirements:

    pip install -r requirements.txt

If PowerShell does not recognise py -3.13, install Python 3.13 first and reopen VS Code.

## 3. Check the dataset

    python preprocess.py

The script checks both splits and prints the number of images in each class.

## 4. Train the model

    python train.py

The default configuration fine-tunes EfficientNet-B0 for 8 epochs with batch size 16. You can override these values:

    python train.py --epochs 10 --batch-size 8

The first run downloads pretrained EfficientNet weights. Training saves the best validation checkpoint to models/best_model.pth and writes training history to history.json. Model weights are ignored by Git.

## 5. Evaluate on the test split

    python test.py

The script prints accuracy, precision, recall, and F1-score, and saves test_metrics.json plus confusion_matrix.csv.

## 6. Run the desktop GUI

    python gui.py

Choose a JPG, JPEG, or PNG MRI image and select Classify Image. Training must finish first so models/best_model.pth exists.

You can also classify an image from the terminal:

    python predict.py "C:\path\to\your\mri_image.jpg"

## 7. Generate an optional Grad-CAM overlay

    python explain.py "C:\path\to\your\mri_image.jpg"

This saves gradcam_output.jpg. Grad-CAM is only a visualization of model activation; it is not a medically validated explanation.

## 8. View training curves

In a second terminal, from the project folder:

    tensorboard --logdir runs

Open the local URL printed by TensorBoard in your browser.

## Troubleshooting

- If the pretrained-weight download fails, check your internet connection and rerun python train.py.
- If training runs on CPU, it can take substantially longer than on a compatible CUDA GPU.
- If FileNotFoundError mentions Training or Testing, recheck the dataset directory layout.
- If the GUI says the checkpoint is missing, complete training before launching gui.py.
- Keep the .venv environment activated when running project commands.

## License and dataset attribution

Code in this repository is provided for educational use. The MRI images are distributed by their respective dataset publisher; review the original dataset page and its current license terms before redistribution or commercial use.
