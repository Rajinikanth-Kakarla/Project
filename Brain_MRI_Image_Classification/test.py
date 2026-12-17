"""Evaluate the saved checkpoint on the dataset's Testing split."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import torch
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from torch.utils.data import DataLoader
from torchvision.datasets import ImageFolder

from data import EXPECTED_CLASSES, get_eval_transform
from model import build_model

ROOT = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the brain MRI classifier.")
    parser.add_argument("--dataset-dir", type=Path, default=ROOT / "dataset")
    parser.add_argument("--checkpoint", type=Path, default=ROOT / "models" / "best_model.pth")
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()

    if not args.checkpoint.is_file():
        raise FileNotFoundError("Model checkpoint not found. Run train.py first.")

    test_dir = args.dataset_dir / "Testing"
    dataset = ImageFolder(test_dir, transform=get_eval_transform())
    if dataset.classes != EXPECTED_CLASSES:
        raise ValueError(f"Expected classes {EXPECTED_CLASSES}; found {dataset.classes}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    checkpoint = torch.load(args.checkpoint, map_location=device, weights_only=True)
    class_names = checkpoint["class_names"]
    model = build_model(num_classes=len(class_names), pretrained=False).to(device)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    loader = DataLoader(
        dataset,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=0,
        pin_memory=device.type == "cuda",
    )
    all_targets, all_predictions = [], []

    with torch.inference_mode():
        for images, labels in loader:
            logits = model(images.to(device, non_blocking=True))
            predictions = logits.argmax(dim=1).cpu().numpy()
            all_predictions.extend(predictions.tolist())
            all_targets.extend(labels.numpy().tolist())

    accuracy = accuracy_score(all_targets, all_predictions)
    report = classification_report(
        all_targets,
        all_predictions,
        labels=list(range(len(class_names))),
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )
    print(f"\nTest accuracy: {accuracy:.2%}")
    print(
        classification_report(
            all_targets,
            all_predictions,
            labels=list(range(len(class_names))),
            target_names=class_names,
            zero_division=0,
        )
    )

    np.savetxt(
        ROOT / "confusion_matrix.csv",
        confusion_matrix(all_targets, all_predictions, labels=list(range(len(class_names)))),
        delimiter=",",
        fmt="%d",
        header="rows=true labels, columns=predicted labels",
        comments="",
    )
    with (ROOT / "test_metrics.json").open("w", encoding="utf-8") as file:
        json.dump({"accuracy": accuracy, "classification_report": report}, file, indent=2)
    print("Saved test_metrics.json and confusion_matrix.csv")


if __name__ == "__main__":
    main()
