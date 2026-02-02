from __future__ import annotations

from pathlib import Path
from typing import List, Dict, Any

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"
MODEL_PATH = MODELS_DIR / "recipe_recommender.pkl"


class RecipeRecommender:
    def __init__(self, model_path: Path = MODEL_PATH) -> None:
        if not model_path.exists():
            raise RuntimeError(
                f"Model file not found at {model_path}. "
                "Run train_model.py before starting the API server."
            )

        payload = joblib.load(model_path)
        self.vectorizer: TfidfVectorizer = payload["vectorizer"]
        self.recipe_matrix = payload["recipe_matrix"]
        self.recipes: List[Dict[str, Any]] = payload["recipes"]

    def suggest_recipe(self, ingredients: List[str], top_k: int = 1) -> List[Dict[str, Any]]:
        if not ingredients:
            return []

        query_text = " ".join(ing.lower().strip() for ing in ingredients if ing.strip())
        if not query_text:
            return []

        query_vec = self.vectorizer.transform([query_text])
        sims = cosine_similarity(query_vec, self.recipe_matrix)[0]

        top_indices = sims.argsort()[::-1][:top_k]

        results: List[Dict[str, Any]] = []
        for idx in top_indices:
            recipe = self.recipes[int(idx)]
            score = float(sims[int(idx)])
            results.append({"score": score, **recipe})
        return results


_recommender: RecipeRecommender | None = None


def get_recommender() -> RecipeRecommender:
    global _recommender
    if _recommender is None:
        _recommender = RecipeRecommender()
    return _recommender
