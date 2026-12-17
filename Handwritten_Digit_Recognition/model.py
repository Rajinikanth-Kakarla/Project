import torch
import torch.nn as nn
import torch.nn.functional as F


class CNN(nn.Module):
    """CNN for classifying 28x28 grayscale MNIST digit images."""

    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3)
        self.pool = nn.MaxPool2d(2, 2)
        self.fc1 = nn.Linear(64 * 5 * 5, 128)
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))  # 28 -> 26 -> 13
        x = self.pool(F.relu(self.conv2(x)))  # 13 -> 11 -> 5
        x = torch.flatten(x, 1)
        x = F.relu(self.fc1(x))
        return self.fc2(x)  # Raw logits for CrossEntropyLoss
