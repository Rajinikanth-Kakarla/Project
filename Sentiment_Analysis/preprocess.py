"""IMDb dataset download, tokenization, vocabulary and batching utilities."""
from collections import Counter
from pathlib import Path
import re
import tarfile
import urllib.request

import torch
from torch.utils.data import Dataset
from torch.nn.utils.rnn import pad_sequence


DATA_URL = "https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz"
TOKEN_PATTERN = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")


def tokenize(text):
    # Strip HTML tags before tokenizing review text.
    text = re.sub(r"<[^>]+>", " ", text.lower())
    return TOKEN_PATTERN.findall(text)


def _safe_extract(archive, destination):
    destination = Path(destination).resolve()
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar.getmembers():
            target = (destination / member.name).resolve()
            if target != destination and destination not in target.parents:
                raise RuntimeError("Unsafe path found in dataset archive.")
        tar.extractall(destination)


def ensure_imdb_dataset(data_dir="dataset"):
    data_dir = Path(data_dir)
    imdb_dir = data_dir / "aclImdb"
    if (imdb_dir / "train" / "pos").is_dir() and (imdb_dir / "test" / "neg").is_dir():
        return imdb_dir

    data_dir.mkdir(parents=True, exist_ok=True)
    archive = data_dir / "aclImdb_v1.tar.gz"

    if not archive.exists():
        print("Downloading IMDb reviews dataset (~84 MB)...")
        request = urllib.request.Request(
            DATA_URL, headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            with archive.open("wb") as output:
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    output.write(chunk)

    print("Extracting IMDb dataset...")
    _safe_extract(archive, data_dir)
    if not (imdb_dir / "train" / "pos").is_dir():
        raise RuntimeError("IMDb archive extracted, but expected folders were not found.")
    return imdb_dir


def read_reviews(split_dir):
    reviews, labels = [], []
    for sentiment, label in (("neg", 0), ("pos", 1)):
        folder = Path(split_dir) / sentiment
        for file_path in sorted(folder.glob("*.txt")):
            reviews.append(file_path.read_text(encoding="utf-8", errors="replace"))
            labels.append(label)
    return reviews, labels


def build_vocab(texts, max_vocab_size=30000, min_freq=2):
    counts = Counter()
    for text in texts:
        counts.update(tokenize(text))

    # 0 is reserved for padding and 1 for unknown tokens.
    vocab = {"<pad>": 0, "<unk>": 1}
    for token, count in counts.most_common():
        if count < min_freq or len(vocab) >= max_vocab_size:
            break
        vocab[token] = len(vocab)
    return vocab


def encode_text(text, vocab, max_length=300):
    tokens = tokenize(text)[:max_length]
    ids = [vocab.get(token, vocab["<unk>"]) for token in tokens]
    if not ids:
        ids = [vocab["<unk>"]]
    return torch.tensor(ids, dtype=torch.long)


class ReviewDataset(Dataset):
    def __init__(self, texts, labels, vocab, max_length=300):
        self.samples = [
            (encode_text(text, vocab, max_length), float(label))
            for text, label in zip(texts, labels)
        ]

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, index):
        return self.samples[index]


def collate_reviews(batch):
    sequences, labels = zip(*batch)
    lengths = torch.tensor([len(seq) for seq in sequences], dtype=torch.long)
    padded = pad_sequence(sequences, batch_first=True, padding_value=0)
    targets = torch.tensor(labels, dtype=torch.float32)
    return padded, lengths, targets
