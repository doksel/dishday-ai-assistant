import json
from pathlib import Path

import ollama
import numpy as np


MODEL = "embeddinggemma"


def load_recipes():
    file_path = Path("data/recipes.json")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def recipe_to_text(recipe):
    return (
        f"Recipe: {recipe['title']}. "
        f"Description: {recipe['description']}. "
        f"Ingredients: {', '.join(recipe['ingredients'])}. "
        f"Calories: {recipe['calories_per_serving']}."
    )


def create_embeddings(texts):
    response = ollama.embed(
        model=MODEL,
        input=texts
    )

    return np.array(response["embeddings"], dtype=np.float32)


def cosine_similarity(vector_a, vector_b):
    numerator = np.dot(vector_a, vector_b)

    denominator = (
        np.linalg.norm(vector_a) *
        np.linalg.norm(vector_b)
    )

    return numerator / denominator


def search_recipes(query, recipes, recipe_embeddings):
    query_embedding = create_embeddings([query])[0]

    results = []

    for recipe, embedding in zip(recipes, recipe_embeddings):
        score = cosine_similarity(query_embedding, embedding)

        results.append({
            "recipe": recipe,
            "score": float(score)
        })

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )


def main():
    recipes = load_recipes()

    # Превращаем каждый рецепт в текст
    recipe_texts = [
        recipe_to_text(recipe)
        for recipe in recipes
    ]

    # Создаём векторы для всех рецептов
    recipe_embeddings = create_embeddings(recipe_texts)

    print(f"Created {len(recipe_embeddings)} embeddings")

    # Проверяем семантический поиск
    query = "Хочу что-нибудь с курицей и овощами"

    results = search_recipes(
        query,
        recipes,
        recipe_embeddings
    )

    print(f"\nSearch query: {query}\n")

    for result in results[:3]:
        recipe = result["recipe"]

        print(f"Recipe: {recipe['title']}")
        print(f"Similarity: {result['score']:.4f}")
        print(f"Calories: {recipe['calories_per_serving']}")
        print("-" * 40)


if __name__ == "__main__":
    main()