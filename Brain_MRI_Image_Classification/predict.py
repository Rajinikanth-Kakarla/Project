"""Load a trained checkpoint and classify one MRI image."""
from __future__ import annotations

import argparse
from pathlib import Path

import torch
from PIL import Image

from data import get_eval_transform
from model import build_model

ROOT = Path(__file__).resolve().parent


class BrainMRIPredictor:
    def __init__(self, checkpoint_path: str | Path | None = None) -> None:
        self.checkpoint_path = Path(checkpoint_path or ROOT / "models" / "best_model.pth")
        if not self.checkpoint_path.is_file():
            raise FileNotFoundError(
                f"Checkpoint not found: {self.checkpoint_path}. Run train.py first."
            )

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        checkpoint = torch.load(
            self.checkpoint_path, map_location=self.device, weights_only=True
        )
        self.class_names = checkpoint["class_names"]
        self.model = build_model(
            num_classes=len(self.class_names), pretrained=False
        ).to(self.device)
        self.model.load_state_dict(checkpoint["model_state_dict"])
        self.model.eval()
        self.transform = get_eval_transform()

    def predict(self, image_path: str | Path) -> dict:
        image_path = Path(image_path)
        if not image_path.is_file():
            raise FileNotFoundError(f"Image not found: {image_path}")

        with Image.open(image_path) as source:
            image = source.convert("RGB")
            tensor = self.transform(image).unsqueeze(0).to(self.device)

        with torch.inference_mode():
            probabilities = torch.softmax(self.model(tensor), dim=1)[0].cpu()

        predicted_index = int(probabilities.argmax().item())
        return {
            "class_name": self.class_names[predicted_index],
            "confidence": float(probabilities[predicted_index].item()),
            "probabilities": {
                name: float(probabilities[index].item())
                for index, name in enumerate(self.class_names)
            },
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Predict the class of one brain MRI image.")
    parser.add_argument("image", type=Path, help="Path to a JPG, JPEG, or PNG image")
    parser.add_argument(
        "--checkpoint", type=Path, default=ROOT / "models" / "best_model.pth"
    )
    args = parser.parse_args()

    predictor = BrainMRIPredictor(args.checkpoint)
    result = predictor.predict(args.image)
    print(f"Predicted class: {result['class_name']}")
    print(f"Model confidence: {result['confidence']:.2%}")
    print("\nClass probabilities:")
    for name, probability in result["probabilities"].items():
        print(f"  {name:12s} {probability:.2%}")


if __name__ == "__main__":
    main()
