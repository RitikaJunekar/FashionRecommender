import os
import csv
import argparse
import logging
import numpy as np

from src.data_loader import list_images
from src.feature_extractor import extract_features
from src.recommender import recommend

# ---------------- LOGGING ----------------
logging.basicConfig(level=logging.INFO)

# ---------------- ARGUMENTS ----------------
parser = argparse.ArgumentParser(description="Fashion Recommendation System")
parser.add_argument(
    "--image",
    required=True,
    help="Path to query image (example: data/images/shirt/1.jpg)"
)
parser.add_argument(
    "--top_k",
    type=int,
    default=5,
    help="Number of recommendations"
)
args = parser.parse_args()

query_image = args.image
top_k = args.top_k

# ---------------- DATA LOADING ----------------
IMAGE_DIR = "data/images"

logging.info("Loading images...")
image_paths = list_images(IMAGE_DIR)

if len(image_paths) == 0:
    raise ValueError("No images found in dataset folder!")

# ---------------- FEATURE EXTRACTION ----------------
logging.info("Extracting features...")
valid_features = []
valid_image_paths = []

for img_path in image_paths:
    feat = extract_features(img_path)
    if feat is not None:
        valid_features.append(feat)
        valid_image_paths.append(img_path)

features = np.array(valid_features)
image_paths = valid_image_paths

# ---------------- QUERY FEATURE ----------------
query_feature = extract_features(query_image)

if query_feature is None:
    raise ValueError("Query image is corrupted or invalid!")

# ---------------- RECOMMENDATION ----------------
results = recommend(query_feature, features, image_paths, top_k)

# ✅ SAFE CATEGORY EXTRACTION (FIXED)
query_category = os.path.basename(os.path.dirname(query_image))
print("Query category:", query_category)

# ---------------- CATEGORY FILTER ----------------
filtered_results = [
    (path, score)
    for path, score in results
    if query_category in path
]

# ---------------- SAVE CSV ----------------
logging.info("Saving recommendations to recommendations.csv")
with open("recommendations.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Image Path", "Similarity Score"])
    for path, score in filtered_results:
        writer.writerow([path, round(score, 3)])

# ---------------- OUTPUT ----------------
print("\nRecommended Images:")
for path, score in filtered_results:
    print(path, "-> similarity:", round(score, 3))

logging.info("Recommendation completed successfully")
