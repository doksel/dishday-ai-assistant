
from typing import Optional


class RecipeService:

    def __init__(self):
        self.recipes = [
            {
                "id": 1,
                "name": "Chicken Salad",
                "calories": 350,
                "protein": 30
            },
            {
                "id": 2,
                "name": "Vegetable Soup",
                "calories": 200,
                "protein": 10
            }
        ]

    def get_all(self) -> list[dict]:
        return self.recipes

    def get_by_id(self, recipe_id: int) -> Optional[dict]:

        for recipe in self.recipes:
            if recipe["id"] == recipe_id:
                return recipe

        return None

    def search(self, query: str) -> list[dict]:

        return [
            recipe
            for recipe in self.recipes
            if query.lower() in recipe["name"].lower()
        ]

    def get_low_calorie_recipes(self, max_calories: int) -> list[dict]:

        return [
            recipe
            for recipe in self.recipes
            if recipe["calories"] <= max_calories
        ]
