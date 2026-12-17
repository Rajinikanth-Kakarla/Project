"""Create an educational Grad-CAM heatmap for a selected MRI image."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image

from predict import BrainMRIPredictor

ROOT = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Grad-CAM overlay.")
    parser.add_argument("image", type=Path, help="MRI image path")
    parser.add_argument("--output", type=Path, default=ROOT / "gradcam_output.jpg")
    parser.add_argument(
        "--checkpoint", type=Path, default=ROOT / "models" / "best_model.pth"
    )
    args = parser.parse_args()

    from pytorch_grad_cam import GradCAM
    from pytorch_grad_cam.utils.image import show_cam_on_image
    from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget

    predictor = BrainMRIPredictor(args.checkpoint)
    prediction = predictor.predict(args.image)
    class_index = predictor.class_names.index(prediction["class_name"])

    with Image.open(args.image) as source:
        image = source.convert("RGB").resize((224, 224))
        rgb_image = np.asarray(image, dtype=np.float32) / 255.0
        input_tensor = predictor.transform(image).unsqueeze(0).to(predictor.device)

    target_layers = [predictor.model.conv_head]
    with GradCAM(model=predictor.model, target_layers=target_layers) as cam:
        grayscale_cam = cam(
            input_tensor=input_tensor,
            targets=[ClassifierOutputTarget(class_index)],
        )[0]

    overlay = show_cam_on_image(rgb_image, grayscale_cam, use_rgb=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(overlay).save(args.output)
    print(f"Predicted class: {prediction['class_name']} ({prediction['confidence']:.2%})")
    print(f"Grad-CAM overlay saved to: {args.output}")


if __name__ == "__main__":
    main()
