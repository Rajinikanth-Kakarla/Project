import os
import tkinter as tk
from tkinter import messagebox

import numpy as np
import torch
from PIL import Image, ImageDraw

from model import CNN


CANVAS_SIZE = 280
BRUSH_SIZE = 18
MODEL_PATH = os.path.join("models", "mnist_cnn.pth")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

if not os.path.isfile(MODEL_PATH):
    raise SystemExit(
        "Trained model not found. Open this folder in the terminal "
        "and run 'python train.py' before launching the GUI."
    )

model = CNN().to(device)
state = torch.load(MODEL_PATH, map_location=device, weights_only=True)
model.load_state_dict(state)
model.eval()


def preprocess_image(image):
    """Convert a black-background drawing to normalized MNIST-like input."""
    array = np.asarray(image, dtype=np.uint8)
    coords = np.argwhere(array > 20)
    if coords.size == 0:
        return None

    y_min, x_min = coords.min(axis=0)
    y_max, x_max = coords.max(axis=0)
    cropped = image.crop((x_min, y_min, x_max + 1, y_max + 1))

    width, height = cropped.size
    scale = 20.0 / max(width, height)
    new_size = (
        max(1, round(width * scale)),
        max(1, round(height * scale)),
    )
    cropped = cropped.resize(new_size, Image.Resampling.LANCZOS)

    digit = Image.new("L", (28, 28), 0)
    offset = ((28 - new_size[0]) // 2, (28 - new_size[1]) // 2)
    digit.paste(cropped, offset)

    pixels = np.asarray(digit, dtype=np.float32) / 255.0
    tensor = torch.from_numpy(pixels).unsqueeze(0).unsqueeze(0)
    tensor = (tensor - 0.1307) / 0.3081
    return tensor.to(device)


def main():
    root = tk.Tk()
    root.title("Handwritten Digit Recognition")
    root.geometry("430x540")
    root.resizable(False, False)
    root.configure(bg="#20242c")

    tk.Label(
        root,
        text="Handwritten Digit Recognition",
        font=("Arial", 17, "bold"),
        bg="#20242c",
        fg="white",
    ).pack(pady=(18, 6))

    tk.Label(
        root,
        text="Draw one digit (0-9) in the canvas",
        font=("Arial", 11),
        bg="#20242c",
        fg="#d6d9df",
    ).pack(pady=5)

    canvas = tk.Canvas(
        root,
        width=CANVAS_SIZE,
        height=CANVAS_SIZE,
        bg="black",
        cursor="cross",
        highlightthickness=2,
        highlightbackground="white",
    )
    canvas.pack(pady=14)

    drawing = Image.new("L", (CANVAS_SIZE, CANVAS_SIZE), 0)
    draw = ImageDraw.Draw(drawing)
    last_point = {"x": None, "y": None}

    result_label = tk.Label(
        root,
        text="Predicted digit: —",
        font=("Arial", 17, "bold"),
        bg="#20242c",
        fg="white",
    )
    result_label.pack(pady=(8, 3))

    confidence_label = tk.Label(
        root,
        text="Confidence: —",
        font=("Arial", 12),
        bg="#20242c",
        fg="#d6d9df",
    )
    confidence_label.pack(pady=3)

    def start_drawing(event):
        last_point["x"], last_point["y"] = event.x, event.y
        r = BRUSH_SIZE // 2
        canvas.create_oval(
            event.x-r, event.y-r, event.x+r, event.y+r,
            fill="white", outline="white",
        )
        draw.ellipse(
            (event.x-r, event.y-r, event.x+r, event.y+r),
            fill=255,
        )

    def continue_drawing(event):
        x1, y1 = last_point["x"], last_point["y"]
        x2, y2 = event.x, event.y
        if x1 is not None:
            canvas.create_line(
                x1, y1, x2, y2, fill="white",
                width=BRUSH_SIZE, capstyle=tk.ROUND, smooth=True,
            )
            draw.line((x1, y1, x2, y2), fill=255, width=BRUSH_SIZE)
            r = BRUSH_SIZE // 2
            draw.ellipse((x2-r, y2-r, x2+r, y2+r), fill=255)
        last_point["x"], last_point["y"] = x2, y2

    def stop_drawing(_event):
        last_point["x"], last_point["y"] = None, None

    canvas.bind("<Button-1>", start_drawing)
    canvas.bind("<B1-Motion>", continue_drawing)
    canvas.bind("<ButtonRelease-1>", stop_drawing)

    def predict():
        tensor = preprocess_image(drawing)
        if tensor is None:
            messagebox.showwarning("Empty canvas", "Please draw a digit first.")
            return

        with torch.inference_mode():
            probabilities = torch.softmax(model(tensor), dim=1)[0]
            confidence, digit = probabilities.max(dim=0)

        result_label.config(
            text=f"Predicted digit: {digit.item()}",
            fg="#00ff99",
        )
        confidence_label.config(
            text=f"Confidence: {confidence.item() * 100:.2f}%"
        )

    def clear():
        canvas.delete("all")
        draw.rectangle((0, 0, CANVAS_SIZE, CANVAS_SIZE), fill=0)
        result_label.config(text="Predicted digit: —", fg="white")
        confidence_label.config(text="Confidence: —")

    buttons = tk.Frame(root, bg="#20242c")
    buttons.pack(pady=14)

    tk.Button(
        buttons, text="Predict", command=predict,
        font=("Arial", 11, "bold"), bg="#087ea4", fg="white",
        activebackground="#066584", width=12, relief=tk.FLAT,
    ).grid(row=0, column=0, padx=8)

    tk.Button(
        buttons, text="Clear", command=clear,
        font=("Arial", 11, "bold"), bg="#c0392b", fg="white",
        activebackground="#922b21", width=12, relief=tk.FLAT,
    ).grid(row=0, column=1, padx=8)

    tk.Label(
        root,
        text="PyTorch CNN • MNIST",
        font=("Arial", 9),
        bg="#20242c",
        fg="#9ba3af",
    ).pack(side=tk.BOTTOM, pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
