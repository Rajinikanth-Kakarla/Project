"""Fine-tune EfficientNet-B0 for four-class brain MRI image classification."""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import ReduceLROnPlateau
from torch.utils.tensorboard import SummaryWriter

from data import build_dataloaders
from model import MODEL_NAME, build_model

ROOT = Path(__file__).resolve().parent
DEFAULT_DATASET = ROOT / "dataset"
MODEL_DIR = ROOT / "models"
RUN_DIR = ROOT / "runs" / "brain_mri"


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def run_epoch(model, loader, loss_function, device, optimizer=None):
    training = optimizer is not None
    model.train(training)
    total_loss = 0.0
    total_correct = 0
    total_items = 0

    for images, labels in loader:
        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        if training:
            optimizer.zero_grad(set_to_none=True)

        with torch.set_grad_enabled(training):
            logits = model(images)
            loss = loss_function(logits, labels)
            if training:
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
                optimizer.step()

        batch_size = labels.size(0)
        total_loss += loss.item() * batch_size
        total_correct += (logits.argmax(dim=1) == labels).sum().item()
        total_items += batch_size

    return total_loss / max(total_items, 1), total_correct / max(total_items, 1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Train the brain MRI classifier.")
    parser.add_argument("--dataset-dir", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--epochs", type=int, default=8)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--learning-rate", type=float, default=1e-4)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if args.epochs < 1 or args.batch_size < 1:
        parser.error("--epochs and --batch-size must be positive integers.")

    set_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Training on: {device}")
    if device.type == "cpu":
        print("CPU training may take considerably longer than GPU training.")

    train_loader, validation_loader, _, class_names = build_dataloaders(
        args.dataset_dir, batch_size=args.batch_size
    )
    print(f"Classes: {class_names}")
    print(f"Training samples: {len(train_loader.dataset):,}")
    print(f"Validation samples: {len(validation_loader.dataset):,}")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    model = build_model(num_classes=len(class_names), pretrained=True).to(device)
    loss_function = nn.CrossEntropyLoss(label_smoothing=0.05)
    optimizer = AdamW(model.parameters(), lr=args.learning_rate, weight_decay=1e-4)
    scheduler = ReduceLROnPlateau(optimizer, mode="max", factor=0.5, patience=2)
    writer = SummaryWriter(log_dir=str(RUN_DIR))

    best_validation_accuracy = -1.0
    history = []

    try:
        for epoch in range(1, args.epochs + 1):
            print(f"\nEpoch {epoch}/{args.epochs}")
            train_loss, train_accuracy = run_epoch(
                model, train_loader, loss_function, device, optimizer
            )
            validation_loss, validation_accuracy = run_epoch(
                model, validation_loader, loss_function, device
            )
            scheduler.step(validation_accuracy)

            current_lr = optimizer.param_groups[0]["lr"]
            print(
                f"Train loss: {train_loss:.4f} | Train accuracy: {train_accuracy:.2%} | "
                f"Val loss: {validation_loss:.4f} | Val accuracy: {validation_accuracy:.2%} | "
                f"LR: {current_lr:.2e}"
            )

            writer.add_scalar("Loss/train", train_loss, epoch)
            writer.add_scalar("Loss/validation", validation_loss, epoch)
            writer.add_scalar("Accuracy/train", train_accuracy, epoch)
            writer.add_scalar("Accuracy/validation", validation_accuracy, epoch)
            writer.add_scalar("LearningRate", current_lr, epoch)

            history.append(
                {
                    "epoch": epoch,
                    "train_loss": train_loss,
                    "train_accuracy": train_accuracy,
                    "validation_loss": validation_loss,
                    "validation_accuracy": validation_accuracy,
                    "learning_rate": current_lr,
                }
            )

            if validation_accuracy > best_validation_accuracy:
                best_validation_accuracy = validation_accuracy
                checkpoint = {
                    "model_name": MODEL_NAME,
                    "model_state_dict": model.state_dict(),
                    "class_names": class_names,
                    "image_size": 224,
                    "validation_accuracy": best_validation_accuracy,
                    "epoch": epoch,
                }
                torch.save(checkpoint, MODEL_DIR / "best_model.pth")
                print("Saved new best checkpoint: models/best_model.pth")

    finally:
        writer.close()

    with (ROOT / "history.json").open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)

    print("\nTraining finished.")
    print(f"Best validation accuracy: {best_validation_accuracy:.2%}")
    print("Checkpoint: models/best_model.pth")
    print("TensorBoard logs: runs/brain_mri")
    print("View logs with: tensorboard --logdir runs")


if __name__ == "__main__":
    main()
