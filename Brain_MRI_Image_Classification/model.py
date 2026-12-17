"""EfficientNet model factory for four-class brain MRI classification."""
from __future__ import annotations

import timm
import torch.nn as nn

MODEL_NAME = "efficientnet_b0"
CLASS_NAMES = ["glioma", "meningioma", "notumor", "pituitary"]


def build_model(num_classes: int = len(CLASS_NAMES), pretrained: bool = True) -> nn.Module:
    """Create an EfficientNet-B0 classifier using timm."""
    return timm.create_model(
        MODEL_NAME,
        pretrained=pretrained,
        num_classes=num_classes,
        drop_rate=0.25,
    )
