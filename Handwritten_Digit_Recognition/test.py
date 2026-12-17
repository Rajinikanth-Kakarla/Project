import os
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from model import CNN


def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model_path = "models/mnist_cnn.pth"

    if not os.path.isfile(model_path):
        raise FileNotFoundError(
            "Trained model not found. Run 'python train.py' first."
        )

    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.1307,), (0.3081,)),
    ])
    test_dataset = datasets.MNIST(
        root="./dataset",
        train=False,
        download=True,
        transform=transform,
    )
    test_loader = DataLoader(
        test_dataset, batch_size=64, shuffle=False, num_workers=0
    )

    model = CNN().to(device)
    state = torch.load(model_path, map_location=device, weights_only=True)
    model.load_state_dict(state)
    model.eval()

    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            predictions = model(images).argmax(dim=1)
            total += labels.size(0)
            correct += (predictions == labels).sum().item()

    print(f"Total test images: {total}")
    print(f"Correct predictions: {correct}")
    print(f"Test accuracy: {100.0 * correct / total:.2f}%")


if __name__ == "__main__":
    main()
