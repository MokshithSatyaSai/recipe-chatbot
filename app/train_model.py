from __future__ import annotations

import json
from pathlib import Path
from typing import List, Dict, Any

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
RECIPES_PATH = DATA_DIR / "recipes.json"
MODEL_PATH = MODELS_DIR / "recipe_recommender.pkl"


def load_recipes() -> List[Dict[str, Any]]:
    with RECIPES_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def train_and_save_model() -> None:
    recipes = load_recipes()
    if not recipes:
        raise RuntimeError("No recipes found in recipes.json")

    corpus = []
    for r in recipes:
        ingredients = r.get("ingredients", [])
        text = " ".join(str(ing).lower() for ing in ingredients)
        corpus.append(text)

    vectorizer = TfidfVectorizer()
    recipe_matrix = vectorizer.fit_transform(corpus)

    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    payload = {
        "vectorizer": vectorizer,
        "recipe_matrix": recipe_matrix,
        "recipes": recipes,
    }

    joblib.dump(payload, MODEL_PATH)
    print(f"Model trained and saved to {MODEL_PATH}")


if __name__ == "__main__":
    train_and_save_model()
