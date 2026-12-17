"""Tkinter desktop interface for the trained brain MRI classifier."""
from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from predict import BrainMRIPredictor


class BrainMRIApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Brain MRI Image Classification")
        self.root.geometry("820x650")
        self.root.minsize(720, 560)

        self.predictor = None
        self.selected_image: Path | None = None
        self.preview_reference = None

        container = ttk.Frame(root, padding=18)
        container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            container,
            text="Brain MRI Image Classification",
            font=("Segoe UI", 20, "bold"),
        ).pack(pady=(0, 5))
        ttk.Label(
            container,
            text="Four-class educational image classifier",
            font=("Segoe UI", 10),
        ).pack(pady=(0, 15))

        content = ttk.Frame(container)
        content.pack(fill=tk.BOTH, expand=True)

        self.image_panel = ttk.Label(
            content, text="Choose an MRI image to preview", anchor=tk.CENTER
        )
        self.image_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        results = ttk.Frame(content, padding=12)
        results.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Button(results, text="Choose MRI Image", command=self.choose_image).pack(
            fill=tk.X, pady=6
        )
        ttk.Button(results, text="Classify Image", command=self.classify).pack(
            fill=tk.X, pady=6
        )

        ttk.Separator(results).pack(fill=tk.X, pady=15)
        ttk.Label(results, text="Prediction", font=("Segoe UI", 12, "bold")).pack(
            anchor=tk.W
        )
        self.prediction_label = ttk.Label(
            results, text="No prediction yet", wraplength=210, font=("Segoe UI", 13)
        )
        self.prediction_label.pack(anchor=tk.W, pady=(8, 14))

        ttk.Label(results, text="Class probabilities", font=("Segoe UI", 10, "bold")).pack(
            anchor=tk.W
        )
        self.probability_labels = {}
        for class_name in ("glioma", "meningioma", "notumor", "pituitary"):
            label = ttk.Label(results, text=f"{class_name}: --")
            label.pack(anchor=tk.W, pady=3)
            self.probability_labels[class_name] = label

        ttk.Label(
            container,
            text=(
                "Educational use only. This software is not a medical device and "
                "must not be used to diagnose, rule out, or guide treatment of disease."
            ),
            wraplength=760,
            foreground="#8a3b12",
            justify=tk.CENTER,
        ).pack(pady=(15, 0))

    def choose_image(self) -> None:
        selected = filedialog.askopenfilename(
            title="Select a brain MRI image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp"), ("All files", "*.*")],
        )
        if not selected:
            return

        self.selected_image = Path(selected)
        try:
            with Image.open(self.selected_image) as image:
                preview = image.convert("RGB")
                preview.thumbnail((470, 470))
                self.preview_reference = ImageTk.PhotoImage(preview)
            self.image_panel.configure(image=self.preview_reference, text="")
            self.prediction_label.configure(text="Ready to classify")
            for class_name, label in self.probability_labels.items():
                label.configure(text=f"{class_name}: --")
        except Exception as error:
            messagebox.showerror("Image error", f"Could not open this image:\n{error}")

    def classify(self) -> None:
        if self.selected_image is None:
            messagebox.showinfo("Select an image", "Choose an MRI image first.")
            return

        try:
            if self.predictor is None:
                self.predictor = BrainMRIPredictor()
            result = self.predictor.predict(self.selected_image)
        except FileNotFoundError as error:
            messagebox.showerror(
                "Model not found",
                f"{error}\n\nTrain the model first by running: python train.py",
            )
            return
        except Exception as error:
            messagebox.showerror("Prediction error", str(error))
            return

        self.prediction_label.configure(
            text=f"{result['class_name']}\nConfidence: {result['confidence']:.2%}"
        )
        for class_name, probability in result["probabilities"].items():
            self.probability_labels[class_name].configure(
                text=f"{class_name}: {probability:.2%}"
            )


def main() -> None:
    root = tk.Tk()
    BrainMRIApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
