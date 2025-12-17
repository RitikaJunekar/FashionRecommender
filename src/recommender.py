import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def recommend(query_feature, all_features, image_paths, top_k=5):
    similarities = cosine_similarity(
        query_feature.reshape(1, -1),
        all_features
    )[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    return [(image_paths[i], similarities[i]) for i in top_indices]
