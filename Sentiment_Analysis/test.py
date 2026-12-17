import os

import torch
from torch.utils.data import DataLoader

from model import BiLSTMSentiment
from preprocess import (
    ReviewDataset,
    collate_reviews,
    ensure_imdb_dataset,
    read_reviews,
)


def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    checkpoint_path = "models/bilstm_imdb.pth"
    if not os.path.isfile(checkpoint_path):
        raise FileNotFoundError("Model not found. Run 'python train.py' first.")

    checkpoint = torch.load(
        checkpoint_path, map_location=device, weights_only=False
    )
    vocab, config = checkpoint["vocab"], checkpoint["config"]

    imdb_dir = ensure_imdb_dataset("dataset")
    test_texts, test_labels = read_reviews(imdb_dir / "test")
    test_dataset = ReviewDataset(
        test_texts, test_labels, vocab, config["max_length"]
    )
    test_loader = DataLoader(
        test_dataset, batch_size=128, shuffle=False,
        num_workers=0, collate_fn=collate_reviews,
    )

    model = BiLSTMSentiment(
        vocab_size=len(vocab),
        embedding_dim=config["embedding_dim"],
        hidden_dim=config["hidden_dim"],
        num_layers=config["num_layers"],
        dropout=config["dropout"],
        pad_idx=vocab["<pad>"],
    ).to(device)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    correct, total = 0, 0
    with torch.inference_mode():
        for tokens, lengths, labels in test_loader:
            tokens, labels = tokens.to(device), labels.to(device)
            logits = model(tokens, lengths)
            predictions = (torch.sigmoid(logits) >= 0.5).float()
            correct += (predictions == labels).sum().item()
            total += labels.numel()

    print(f"Test reviews: {total}")
    print(f"Correct predictions: {correct}")
    print(f"Test accuracy: {100.0 * correct / total:.2f}%")


if __name__ == "__main__":
    main()
