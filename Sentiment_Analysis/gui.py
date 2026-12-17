import tkinter as tk
from tkinter import messagebox

from predict import SentimentPredictor


def main():
    try:
        predictor = SentimentPredictor()
    except (FileNotFoundError, RuntimeError, KeyError) as exc:
        raise SystemExit(
            f"{exc}\nTrain the model first by running: python train.py"
        )

    root = tk.Tk()
    root.title("IMDb Sentiment Analysis - BiLSTM")
    root.geometry("650x520")
    root.minsize(560, 460)
    root.configure(bg="#20242c")

    tk.Label(
        root,
        text="Movie Review Sentiment Analysis",
        font=("Arial", 19, "bold"),
        bg="#20242c",
        fg="white",
    ).pack(pady=(22, 8))

    tk.Label(
        root,
        text="Enter an English movie review to classify its sentiment.",
        font=("Arial", 11),
        bg="#20242c",
        fg="#cbd5e1",
    ).pack(pady=(0, 12))

    review_box = tk.Text(
        root,
        height=9,
        width=65,
        wrap=tk.WORD,
        font=("Arial", 11),
        padx=10,
        pady=10,
        bg="#111827",
        fg="white",
        insertbackground="white",
        relief=tk.FLAT,
    )
    review_box.pack(fill=tk.BOTH, expand=True, padx=28, pady=8)

    result = tk.Label(
        root,
        text="Sentiment: —",
        font=("Arial", 18, "bold"),
        bg="#20242c",
        fg="white",
    )
    result.pack(pady=(12, 4))

    confidence = tk.Label(
        root,
        text="Confidence: —",
        font=("Arial", 12),
        bg="#20242c",
        fg="#cbd5e1",
    )
    confidence.pack(pady=4)

    def classify():
        text = review_box.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Missing review", "Please enter a review.")
            return

        try:
            sentiment, score, _ = predictor.predict(text)
        except Exception as exc:
            messagebox.showerror("Prediction error", str(exc))
            return

        color = "#34d399" if sentiment == "Positive" else "#fb7185"
        result.config(text=f"Sentiment: {sentiment.upper()}", fg=color)
        confidence.config(text=f"Confidence: {score * 100:.2f}%")

    def clear():
        review_box.delete("1.0", tk.END)
        result.config(text="Sentiment: —", fg="white")
        confidence.config(text="Confidence: —")

    buttons = tk.Frame(root, bg="#20242c")
    buttons.pack(pady=16)

    tk.Button(
        buttons, text="Analyze Sentiment", command=classify,
        font=("Arial", 11, "bold"), bg="#087ea4", fg="white",
        width=19, relief=tk.FLAT, padx=8, pady=8,
    ).grid(row=0, column=0, padx=8)

    tk.Button(
        buttons, text="Clear", command=clear,
        font=("Arial", 11, "bold"), bg="#c0392b", fg="white",
        width=12, relief=tk.FLAT, padx=8, pady=8,
    ).grid(row=0, column=1, padx=8)

    tk.Label(
        root,
        text="PyTorch BiLSTM • IMDb Movie Reviews",
        font=("Arial", 9),
        bg="#20242c",
        fg="#9ca3af",
    ).pack(side=tk.BOTTOM, pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
