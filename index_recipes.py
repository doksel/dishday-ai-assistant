
import json
from pathlib import Path

import chromadb
import ollama


MODEL = "embeddinggemma"

BASE_DIR = Path(__file__).resolve().parent

RECIPES_PATH = BASE_DIR / "data" / "recipes.json"
CHROMA_PATH = BASE_DIR / "data" / "chroma"


# Создаём постоянное подключение к ChromaDB
client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

# Получаем коллекцию или создаём её
collection = client.get_or_create_collection(
    name="dishday_recipes",
    configuration={
        "hnsw": {
            "space": "cosine"
        }
    }
)


def load_recipes():
    with open(RECIPES_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def recipe_to_text(recipe):
    return (
        f"Recipe: {recipe['name']}. "
        f"Description: {recipe['description']}. "
        f"Ingredients: {', '.join(recipe['ingredients'])}. "
        f"Calories: {recipe['calories']}. "
        f"Protein: {recipe['protein']} grams. "
        f"Cooking time: {recipe['cooking_time']} minutes."
    )


def create_embeddings(texts):
    response = ollama.embed(
        model=MODEL,
        input=texts
    )

    return response.embeddings


def index_recipes():
    recipes = load_recipes()

    # Получаем ID всех рецептов
    recipe_ids = [
        str(recipe["id"])
        for recipe in recipes
    ]

    # Проверяем, какие ID уже находятся в базе
    existing = collection.get(
        ids=recipe_ids,
        include=[]
    )

    existing_ids = set(existing["ids"])

    # Оставляем только новые рецепты
    new_recipes = [
        recipe
        for recipe in recipes
        if str(recipe["id"]) not in existing_ids
    ]

    if not new_recipes:
        print("All recipes are already indexed.")
        return

    print(f"New recipes to index: {len(new_recipes)}")

    documents = [
        recipe_to_text(recipe)
        for recipe in new_recipes
    ]

    embeddings = create_embeddings(documents)

    ids = [
        str(recipe["id"])
        for recipe in new_recipes
    ]

    metadatas = [
        {
            "name": recipe["name"],
            "calories": recipe["calories"],
            "protein": recipe["protein"],
            "cooking_time": recipe["cooking_time"]
        }
        for recipe in new_recipes
    ]

    # Сохраняем всё в ChromaDB
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully indexed: {len(new_recipes)}")
    print(f"Total recipes in database: {collection.count()}")


if __name__ == "__main__":
    index_recipes()
