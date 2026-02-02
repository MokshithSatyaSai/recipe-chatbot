from __future__ import annotations

from typing import List, Any, Dict

from fastapi import FastAPI
from pydantic import BaseModel

from .model import get_recommender


class RecipeRequest(BaseModel):
    ingredients: List[str]


class RecipeResponse(BaseModel):
    title: str
    ingredients: List[str]
    instructions: List[str]
    score: float
    message: str


app = FastAPI(title="Local Recipe Chatbot API")


@app.get("/")
async def root() -> Dict[str, str]:
    return {"message": "Recipe Chatbot API is running. POST /suggest_recipe with ingredients."}


@app.post("/suggest_recipe", response_model=RecipeResponse)
async def suggest_recipe(request: RecipeRequest) -> Any:
    recommender = get_recommender()
    results = recommender.suggest_recipe(request.ingredients, top_k=1)

    if not results:
        return {
            "title": "No recipe found",
            "ingredients": [],
            "instructions": [
                "Try adding more specific ingredients like 'egg', 'onion', 'tomato'."
            ],
            "score": 0.0,
            "message": "I couldn't find a matching recipe. Please try different ingredients.",
        }

    best = results[0]
    title = best.get("title", "Unknown Recipe")
    ingredients = [str(i) for i in best.get("ingredients", [])]
    instructions = [str(s) for s in best.get("instructions", [])]
    score = float(best.get("score", 0.0))

    message = (
        f"Based on your ingredients, I recommend: {title}. "
        f"It uses: {', '.join(ingredients)}.\n\n"
        f"Steps:\n" + "\n".join(f"- {step}" for step in instructions)
    )

    return {
        "title": title,
        "ingredients": ingredients,
        "instructions": instructions,
        "score": score,
        "message": message,
    }
