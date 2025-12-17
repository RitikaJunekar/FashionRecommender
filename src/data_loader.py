import os

def list_images(image_dir):
    """
    Returns list of image file paths
    """
    images = []
    for root, _, files in os.walk(image_dir):
        for file in files:
            if file.lower().endswith((".jpg", ".png", ".jpeg")):
                images.append(os.path.join(root, file))
    return images


if __name__ == "__main__":
    imgs = list_images("data")
    print(f"Found {len(imgs)} images")
