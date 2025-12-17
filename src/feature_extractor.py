import torch
from torchvision import models, transforms
from PIL import Image
import numpy as np

model = models.resnet18(pretrained=True)
model.eval()
model = torch.nn.Sequential(*list(model.children())[:-1])

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

def extract_features(image_path):
    try:
        image = Image.open(image_path).convert("RGB")
    except Exception:
        return None  # skip corrupted images

    image = transform(image).unsqueeze(0)

    with torch.no_grad():
        features = model(image)

    return features.squeeze().numpy()
