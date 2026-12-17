import os
import random

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, random_split

from model import BiLSTMSentiment
from preprocess import (
    ReviewDataset,
    build_vocab,
    collate_reviews,
    ensure_imdb_dataset,
    read_reviews,
)


def main():
    random.seed(42)
    torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Training on: {device}")

    imdb_dir = ensure_imdb_dataset("dataset")
    train_texts, train_labels = read_reviews(imdb_dir / "train")
    vocab = build_vocab(train_texts, max_vocab_size=30000, min_freq=2)
    print(f"Loaded {len(train_texts)} training reviews; vocabulary: {len(vocab)}")

    full_dataset = ReviewDataset(train_texts, train_labels, vocab, max_length=300)
    val_size = 2500
    train_size = len(full_dataset) - val_size
    train_set, val_set = random_split(
        full_dataset,
        [train_size, val_size],
        generator=torch.Generator().manual_seed(42),
    )

    train_loader = DataLoader(
        train_set, batch_size=64, shuffle=True,
        num_workers=0, collate_fn=collate_reviews,
    )
    val_loader = DataLoader(
        val_set, batch_size=128, shuffle=False,
        num_workers=0, collate_fn=collate_reviews,
    )

    config = {
        "embedding_dim": 128,
        "hidden_dim": 128,
        "num_layers": 1,
        "dropout": 0.3,
        "max_length": 300,
    }
    model = BiLSTMSentiment(
        vocab_size=len(vocab),
        embedding_dim=config["embedding_dim"],
        hidden_dim=config["hidden_dim"],
        num_layers=config["num_layers"],
        dropout=config["dropout"],
        pad_idx=vocab["<pad>"],
    ).to(device)

    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    epochs = 5
    best_val_accuracy = 0.0

    for epoch in range(epochs):
        model.train()
        total_loss = 0.0

        for tokens, lengths, labels in train_loader:
            tokens, labels = tokens.to(device), labels.to(device)
            optimizer.zero_grad()
            logits = model(tokens, lengths)
            loss = criterion(logits, labels)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()
            total_loss += loss.item()

        model.eval()
        correct, total = 0, 0
        with torch.no_grad():
            for tokens, lengths, labels in val_loader:
                tokens, labels = tokens.to(device), labels.to(device)
                logits = model(tokens, lengths)
                predictions = (torch.sigmoid(logits) >= 0.5).float()
                correct += (predictions == labels).sum().item()
                total += labels.numel()

        val_accuracy = 100.0 * correct / total
        avg_loss = total_loss / max(1, len(train_loader))
        print(
            f"Epoch {epoch + 1}/{epochs} | "
            f"Train loss: {avg_loss:.4f} | "
            f"Validation accuracy: {val_accuracy:.2f}%"
        )

        if val_accuracy > best_val_accuracy:
            best_val_accuracy = val_accuracy
            os.makedirs("models", exist_ok=True)
            torch.save(
                {
                    "model_state_dict": model.state_dict(),
                    "vocab": vocab,
                    "config": config,
                    "best_val_accuracy": best_val_accuracy,
                },
                "models/bilstm_imdb.pth",
            )

    print(f"Training complete. Best validation accuracy: {best_val_accuracy:.2f}%")
    print("Saved model: models/bilstm_imdb.pth")


if __name__ == "__main__":
    main()
