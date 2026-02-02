from __future__ import annotations

import sys
from typing import List

import requests

API_URL = "http://127.0.0.1:8000/suggest_recipe"


def ask_recipe(ingredients: List[str]) -> str:
    payload = {"ingredients": ingredients}
    try:
        resp = requests.post(API_URL, json=payload, timeout=30)
        resp.raise_for_status()
    except requests.RequestException as exc:
        return f"Error contacting API: {exc}"

    data = resp.json()
    return data.get("message", "No response from API")


def main() -> None:
    print("Recipe Chatbot CLI")
    print("Type ingredients separated by commas (e.g., egg, onion) or 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        ingredients = [part.strip() for part in user_input.split(",") if part.strip()]
        if not ingredients:
            print("Please enter at least one ingredient.")
            continue

        reply = ask_recipe(ingredients)
        print(f"\nBot: {reply}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
