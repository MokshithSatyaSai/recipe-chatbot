# Local Recipe Chatbot (Task 2)

This project is a simple **local recipe chatbot** that runs entirely on your machine. It exposes a FastAPI server that serves a small ML model trained on recipe data and includes a CLI chatbot interface.

When you enter ingredients like `egg, onion`, the chatbot suggests the most relevant recipe from the dataset and returns full instructions.

---

## 1. Features

- Local model (TF–IDF + cosine similarity) trained on custom recipes dataset.
- FastAPI server exposing `/suggest_recipe` endpoint that returns JSON.
- CLI chatbot that talks to the FastAPI server.
- Fully runnable on a standard Windows/Linux laptop with only Python + `pip`.

---

## 2. Project Structure

- `app/`
  - `main.py` – FastAPI app exposing the recipe suggestion API.
  - `model.py` – Loads the trained model and performs recipe suggestions.
  - `train_model.py` – Trains the TF–IDF model on `data/recipes.json` and saves it to `models/`.
- `cli/`
  - `chat_cli.py` – Simple terminal chatbot that calls the FastAPI API.
- `data/`
  - `recipes.json` – Sample dataset with multiple egg/onion-based recipes and others.
- `models/`
  - (created after training) `recipe_recommender.pkl` – Saved TF–IDF model and recipes.
- `requirements.txt` – Python dependencies.

---

## 3. Prerequisites

- Python 3.9+ installed
- `pip` available in your PATH

On Windows, you can check with:

```bash
python --version
pip --version
```

On Linux:

```bash
python3 --version
pip3 --version
```

---

## 4. Installation

From the `recipe_chatbot` folder, install dependencies:

### Windows

```bash
cd "AI Devolopment/recipe_chatbot"
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Linux

```bash
cd "AI Devolopment/recipe_chatbot"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 5. Train the Local Model (Fine-Tuning on Recipes)

The model is a TF–IDF vectorizer trained on the recipe ingredients from `data/recipes.json`. You can treat this as a lightweight form of **fine-tuning** on your custom recipe dataset.

From the project root (`recipe_chatbot`):

### Windows

```bash
.venv\Scripts\activate
python -m app.train_model
```

### Linux

```bash
source .venv/bin/activate
python -m app.train_model
```

This will create `models/recipe_recommender.pkl`.

---

## 6. Run the FastAPI Server

Start the API server using Uvicorn.

### Windows

```bash
.venv\Scripts\activate
uvicorn app.main:app --reload
```

### Linux

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

By default the server runs at: `http://127.0.0.1:8000`

You can check that it’s running by visiting:

- `http://127.0.0.1:8000/` – Health check message
- `http://127.0.0.1:8000/docs` – Interactive Swagger UI for the API

---

## 7. Using the API Directly

### Endpoint

- `POST /suggest_recipe`

### Request Body (JSON)

```json
{
  "ingredients": ["egg", "onion"]
}
```

### Example `curl` Request

```bash
curl -X POST "http://127.0.0.1:8000/suggest_recipe" \
  -H "Content-Type: application/json" \
  -d "{\"ingredients\":[\"egg\",\"onion\"]}"
```

### Sample JSON Response

```json
{
  "title": "Simple Egg Omelette",
  "ingredients": [
    "egg",
    "onion",
    "salt",
    "black pepper",
    "oil"
  ],
  "instructions": [
    "Crack the eggs into a bowl and whisk until smooth.",
    "Finely chop the onion.",
    "Heat oil in a non-stick pan over medium heat.",
    "Add chopped onion and sauté until translucent.",
    "Pour the beaten eggs over the onions.",
    "Season with salt and black pepper.",
    "Cook until the bottom is set, then fold and cook for another minute.",
    "Serve hot."
  ],
  "score": 0.85,
  "message": "Based on your ingredients, I recommend: Simple Egg Omelette. It uses: egg, onion, salt, black pepper, oil.\n\nSteps:\n- Crack the eggs into a bowl and whisk until smooth.\n- Finely chop the onion.\n- Heat oil in a non-stick pan over medium heat.\n- Add chopped onion and sauté until translucent.\n- Pour the beaten eggs over the onions.\n- Season with salt and black pepper.\n- Cook until the bottom is set, then fold and cook for another minute.\n- Serve hot."
}
```

(Note: `score` will vary; it’s the similarity score from the TF–IDF model.)

---

## 8. Chatbot CLI Usage

With the FastAPI server running on `127.0.0.1:8000`, start the CLI chatbot.

### Windows

```bash
.venv\Scripts\activate
python -m cli.chat_cli
```

### Linux

```bash
source .venv/bin/activate
python -m cli.chat_cli
```

You should see:

```text
Recipe Chatbot CLI
Type ingredients separated by commas (e.g., egg, onion) or 'quit' to exit.

You:
```

Type for example:

```text
egg, onion
```

Expected conversation:

```text
You: egg, onion

Bot: Based on your ingredients, I recommend: Simple Egg Omelette. It uses: egg, onion, salt, black pepper, oil.

Steps:
- Crack the eggs into a bowl and whisk until smooth.
- Finely chop the onion.
- Heat oil in a non-stick pan over medium heat.
- Add chopped onion and sauté until translucent.
- Pour the beaten eggs over the onions.
- Season with salt and black pepper.
- Cook until the bottom is set, then fold and cook for another minute.
- Serve hot.
```

You can try other inputs such as:

- `egg, tomato, chili`
- `onion`
- `egg, rice, peas`

The chatbot will select the most relevant recipe from `data/recipes.json`.

---

## 9. Customizing / Adding More Recipes

To add more recipes:

1. Open `data/recipes.json`.
2. Append a new object with the following structure:

```json
{
  "id": 11,
  "title": "Your Recipe Name",
  "ingredients": ["ingredient1", "ingredient2"],
  "instructions": [
    "Step 1...",
    "Step 2..."
  ]
}
```

3. Save the file.
4. Re-run the training script:

```bash
python -m app.train_model
```

The model will now include the new recipes in its suggestions.

---

## 10. Notes on "Local LLM" Aspect

This project uses a **lightweight ML model (TF–IDF + cosine similarity)** instead of a large language model (LLM) to remain easy to run on a standard laptop with minimal setup.

If you want to integrate a true local LLM later (e.g., via `llama.cpp`, `ollama`, or Hugging Face models), you can:

- Keep the FastAPI interface as-is.
- Swap the implementation in `app/model.py` to call your LLM instead of TF–IDF.

The rest of the project structure (training data, API, CLI) will still work.

---

## 11. Quick Verification Checklist

1. **Install dependencies** – `pip install -r requirements.txt`.
2. **Train the model** – `python -m app.train_model` (creates `models/recipe_recommender.pkl`).
3. **Run API** – `uvicorn app.main:app --reload`.
4. **Test API** – POST to `/suggest_recipe` with `{"ingredients":["egg","onion"]}`.
5. **Run CLI** – `python -m cli.chat_cli` and type `egg, onion`.

If all steps succeed and you get a sensible recipe suggestion, the setup is complete.
