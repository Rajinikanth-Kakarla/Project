"""Reusable single-review sentiment prediction."""
import os
import torch

from model import BiLSTMSentiment
from preprocess import encode_text


class SentimentPredictor:
    def __init__(self, checkpoint_path="models/bilstm_imdb.pth"):
        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )
        if not os.path.isfile(checkpoint_path):
            raise FileNotFoundError(
                "Trained model not found. Run 'python train.py' first."
            )

        # Only load checkpoints produced by this project's own training script.
        checkpoint = torch.load(
            checkpoint_path, map_location=self.device, weights_only=False
        )
        self.vocab = checkpoint["vocab"]
        self.config = checkpoint["config"]

        self.model = BiLSTMSentiment(
            vocab_size=len(self.vocab),
            embedding_dim=self.config["embedding_dim"],
            hidden_dim=self.config["hidden_dim"],
            num_layers=self.config["num_layers"],
            dropout=self.config["dropout"],
            pad_idx=self.vocab["<pad>"],
        ).to(self.device)
        self.model.load_state_dict(checkpoint["model_state_dict"])
        self.model.eval()

    def predict(self, review):
        tokens = encode_text(
            review, self.vocab, self.config["max_length"]
        ).unsqueeze(0).to(self.device)
        lengths = torch.tensor([tokens.size(1)], dtype=torch.long)

        with torch.inference_mode():
            probability_positive = torch.sigmoid(
                self.model(tokens, lengths)
            ).item()

        label = "Positive" if probability_positive >= 0.5 else "Negative"
        confidence = (
            probability_positive
            if label == "Positive"
            else 1.0 - probability_positive
        )
        return label, confidence, probability_positive


if __name__ == "__main__":
    predictor = SentimentPredictor()
    while True:
        review = input("Enter a review (or 'quit' to exit): ").strip()
        if review.lower() in {"quit", "exit"}:
            break
        if not review:
            print("Please enter some text.")
            continue
        sentiment, confidence, _ = predictor.predict(review)
        print(f"{sentiment} (confidence: {confidence * 100:.2f}%)")
