
from pathlib import Path

import chromadb
import ollama


MODEL = "embeddinggemma"

BASE_DIR = Path(__file__).resolve().parent
CHROMA_PATH = BASE_DIR / "data" / "chroma"

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = client.get_collection(
    name="dishday_recipes"
)


def create_query_embedding(query: str):
    response = ollama.embed(
        model=MODEL,
        input=query
    )

    return response.embeddings[0]


def search_recipes(query: str, limit: int = 3):
    query_embedding = create_query_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(limit, collection.count())
    )

    recipes = []

    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]

        recipes.append({
            "id": results["ids"][0][i],
            "name": results["metadatas"][0][i]["name"],
            "calories": results["metadatas"][0][i]["calories"],
            "protein": results["metadatas"][0][i]["protein"],
            "cooking_time": results["metadatas"][0][i]["cooking_time"],
            "distance": distance,
            "document": results["documents"][0][i]
        })

    return recipes


if __name__ == "__main__":
    query = "Хочу белковый ужин с курицей и овощами"

    results = search_recipes(query)

    print(f"\nQuery: {query}\n")

    for recipe in results:
        print(f"Recipe: {recipe['name']}")
        print(f"Calories: {recipe['calories']}")
        print(f"Protein: {recipe['protein']} g")
        print(f"Cooking time: {recipe['cooking_time']} min")
        print(f"Distance: {recipe['distance']:.4f}")
        print("-" * 40)
