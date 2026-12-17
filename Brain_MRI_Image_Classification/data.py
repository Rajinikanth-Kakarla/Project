"""Dataset loading and consistent MRI preprocessing."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import torch
from monai.transforms import Compose, EnsureChannelFirst, EnsureType, Resize
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms

EXPECTED_CLASSES = ["glioma", "meningioma", "notumor", "pituitary"]
IMAGE_SIZE = 224
IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


class MRIImageTransform:
    """Use MONAI for channel handling/resizing and torchvision for augmentation."""

    def __init__(self, training: bool = False) -> None:
        self.augmentation = transforms.Compose(
            [
                transforms.RandomRotation(degrees=8),
                transforms.ColorJitter(brightness=0.08, contrast=0.08),
            ]
        ) if training else None
        self.medical_preprocess = Compose(
            [
                EnsureChannelFirst(channel_dim=-1),
                Resize(spatial_size=(IMAGE_SIZE, IMAGE_SIZE), mode="bilinear"),
                EnsureType(dtype=torch.float32, track_meta=False),
            ]
        )
        self.normalize = transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD)

    def __call__(self, image):
        image = image.convert("RGB")
        if self.augmentation is not None:
            image = self.augmentation(image)

        image_array = np.asarray(image, dtype=np.uint8)
        tensor = self.medical_preprocess(image_array)
        tensor = tensor / 255.0
        return self.normalize(tensor)


def get_eval_transform() -> MRIImageTransform:
    return MRIImageTransform(training=False)


def build_dataloaders(
    dataset_dir: str | Path,
    batch_size: int = 16,
    validation_fraction: float = 0.15,
    seed: int = 42,
    num_workers: int = 0,
):
    """Build stratified train/validation loaders and the held-out test loader."""
    root = Path(dataset_dir)
    train_dir = root / "Training"
    test_dir = root / "Testing"

    if not train_dir.is_dir() or not test_dir.is_dir():
        raise FileNotFoundError(
            "Dataset folders not found. Expected dataset/Training and dataset/Testing."
        )

    train_augmented = datasets.ImageFolder(train_dir, transform=MRIImageTransform(True))
    train_evaluation = datasets.ImageFolder(train_dir, transform=get_eval_transform())
    test_dataset = datasets.ImageFolder(test_dir, transform=get_eval_transform())

    for dataset in (train_augmented, train_evaluation, test_dataset):
        if dataset.classes != EXPECTED_CLASSES:
            raise ValueError(
                f"Expected class folders {EXPECTED_CLASSES}, found {dataset.classes} in {dataset.root}"
            )

    indices = np.arange(len(train_augmented))
    labels = np.asarray(train_augmented.targets)
    train_indices, validation_indices = train_test_split(
        indices,
        test_size=validation_fraction,
        random_state=seed,
        stratify=labels,
    )

    train_subset = Subset(train_augmented, train_indices.tolist())
    validation_subset = Subset(train_evaluation, validation_indices.tolist())

    loader_options = {
        "batch_size": batch_size,
        "num_workers": num_workers,
        "pin_memory": torch.cuda.is_available(),
    }
    train_loader = DataLoader(train_subset, shuffle=True, **loader_options)
    validation_loader = DataLoader(validation_subset, shuffle=False, **loader_options)
    test_loader = DataLoader(test_dataset, shuffle=False, **loader_options)
    return train_loader, validation_loader, test_loader, EXPECTED_CLASSES
