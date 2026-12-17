"""Check the extracted dataset structure and report image counts."""
from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from torchvision.datasets import ImageFolder

from data import EXPECTED_CLASSES


def inspect_split(split_path: Path) -> int:
    if not split_path.is_dir():
        raise FileNotFoundError(f"Missing folder: {split_path}")
    dataset = ImageFolder(split_path)
    if dataset.classes != EXPECTED_CLASSES:
        raise ValueError(
            f"{split_path} must contain these folders: {', '.join(EXPECTED_CLASSES)}. "
            f"Found: {', '.join(dataset.classes)}"
        )

    counts = Counter(dataset.targets)
    print(f"\n{split_path}: {len(dataset):,} images")
    for index, class_name in enumerate(dataset.classes):
        print(f"  {class_name:12s} {counts[index]:5,d}")
    return len(dataset)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the Brain MRI dataset folders.")
    parser.add_argument("--dataset-dir", default="dataset", help="Dataset root folder")
    args = parser.parse_args()

    root = Path(args.dataset_dir)
    training_count = inspect_split(root / "Training")
    testing_count = inspect_split(root / "Testing")
    print(f"\nTotal images found: {training_count + testing_count:,}")
    print("Dataset structure looks valid.")


if __name__ == "__main__":
    main()
