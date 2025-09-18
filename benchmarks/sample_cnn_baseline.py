# A tiny PyTorch baseline skeleton (not intended to be run as-is without installing packages)
import torch
import torch.nn as nn
import torch.optim as optim

class TinyCNN(nn.Module):
    def __init__(self, in_channels=3, n_classes=2):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(in_channels, 8, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(8, 16, 3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d(1),
            nn.Flatten(),
            nn.Linear(16, n_classes)
        )

    def forward(self, x):
        return self.net(x)

if __name__ == '__main__':
    model = TinyCNN()
    x = torch.randn(2,3,64,64)
    print('Model output shape:', model(x).shape)
