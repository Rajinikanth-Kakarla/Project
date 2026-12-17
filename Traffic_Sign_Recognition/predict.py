"""Predict the top traffic-sign classes for one image."""
import argparse

from src.inference import load_artifacts, predict_image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True, help="Path to a traffic-sign image")
    args = parser.parse_args()

    model, class_names = load_artifacts()
    for result in predict_image(model, class_names, args.image):
        print(
            f"{result['class_id']:02d} | {result['class_name']} | "
            f"{result['confidence']:.2%}"
        )


if __name__ == "__main__":
    main()
