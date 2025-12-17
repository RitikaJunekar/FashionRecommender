import os
import requests

DATASET = {
    "shirt": [
        "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab",
        "https://images.unsplash.com/photo-1503341455253-b2e723bb3dbb",
        "https://images.unsplash.com/photo-1512436991641-6745cdb1723f",
        "https://images.unsplash.com/photo-1514996937319-344454492b37",
        "https://images.unsplash.com/photo-1520975916090-3105956dac38"
    ],
    "jeans": [
        "https://images.unsplash.com/photo-1541099649105-f69ad21f3246",
        "https://images.unsplash.com/photo-1514996937319-344454492b37",
        "https://images.unsplash.com/photo-1512436991641-6745cdb1723f",
        "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab",
        "https://images.unsplash.com/photo-1503341455253-b2e723bb3dbb"
    ],
    "dress": [
        "https://images.unsplash.com/photo-1520975916090-3105956dac38",
        "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e",
        "https://images.unsplash.com/photo-1515378791036-0648a3ef77b2",
        "https://images.unsplash.com/photo-1483985988355-763728e1935b",
        "https://images.unsplash.com/photo-1503341455253-b2e723bb3dbb"
    ],
    "shoes": [
        "https://images.unsplash.com/photo-1542291026-7eec264c27ff",
        "https://images.unsplash.com/photo-1528701800489-20be3cfdcb1f",
        "https://images.unsplash.com/photo-1519744792095-2f2205e87b6f",
        "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77",
        "https://images.unsplash.com/photo-1491553895911-0055eca6402d"
    ]
}

BASE_DIR = "data/images"

def download_images():
    for category, urls in DATASET.items():
        folder = os.path.join(BASE_DIR, category)
        os.makedirs(folder, exist_ok=True)

        for i, url in enumerate(urls):
            img_path = os.path.join(folder, f"{i+1}.jpg")
            if os.path.exists(img_path):
                continue

            response = requests.get(url)
            with open(img_path, "wb") as f:
                f.write(response.content)

        print(f"Downloaded {len(urls)} images for {category}")

if __name__ == "__main__":
    download_images()
