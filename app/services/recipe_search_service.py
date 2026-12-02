from pathlib import Path

import chromadb
import ollama


MODEL = "embeddinggemma"

BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_PATH = BASE_DIR / "data" / "chroma"


class RecipeSearchService:
    def __init__(self):
        # Подключаемся к уже существующей локальной базе ChromaDB
        self.client = chromadb.PersistentClient(
            path=str(CHROMA_PATH)
        )

        self.collection = self.client.get_collection(
            name="dishday_recipes"
        )

    def create_embedding(self, text: str) -> list[float]:
        # Превращаем пользовательский запрос в embedding
        response = ollama.embed(
            model=MODEL,
            input=text
        )

        return response.embeddings[0]

    def search(self, query: str, limit: int = 3) -> list[dict]:
        if self.collection.count() == 0:
            return []

        query_embedding = self.create_embedding(query)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(limit, self.collection.count())
        )

        recipes = []

        for i in range(len(results["ids"][0])):
            metadata = results["metadatas"][0][i]

            recipes.append({
                "id": results["ids"][0][i],
                "name": metadata["name"],
                "calories": metadata["calories"],
                "protein": metadata["protein"],
                "cooking_time": metadata["cooking_time"],
                "distance": results["distances"][0][i],
                "description": results["documents"][0][i]
            })

        return recipes