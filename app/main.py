
from fastapi import FastAPI, HTTPException
from app.utils.helpers import calculate_calories, format_recipe_name
# from app.utils.helpers import search_recipes
from app.utils.helpers import get_recipe_info, get_user_name
from app.utils.helpers import Recipe

from app.services.recipe_service import RecipeService


# API instance
app = FastAPI(
    title="Dishday AI Assistant",
    description="AI backend with RAG",
    version="0.1.0"
)

recipe_service = RecipeService()

@app.get("/")
async def root():
    return {
        "message": "Dishday AI Assistant is running"
    }

@app.get("/health")
async def health():
    return {
        "status": "ok"
    }

@app.get("/recipes")
async def get_recipes():
    return recipe_service.get_all()


@app.get("/recipes/{recipe_id}")
async def get_recipe(recipe_id: int):

    recipe = recipe_service.get_by_id(recipe_id)

    if recipe is None:
        raise HTTPException(
            status_code=404,
            detail="Recipe not found"
        )

    return recipe

@app.get("/recipes/search")
async def search_recipes(q: str):
    return recipe_service.search(q)

@app.get("/recipes/low-calorie")
async def get_low_calorie_recipes(max_calories: int):
    return recipe_service.get_low_calorie_recipes(max_calories)

print(f'LOW_CALORIE_RECIPES: {recipe_service.get_low_calorie_recipes(250)}')


# Functions from helpers.py
recipe = format_recipe_name(" Chicken with broccoli ")
print(f'Recipe: {recipe}')

calories = calculate_calories(
    protein=30,
    carbs=40,
    fat=15
)
print(f'Calories: {calories}')

# search_limit = search_recipes()
# print(f'Search limit (default): {search_limit}')
# search_limit = search_recipes(20)
# print(f'Search limit (20): {search_limit}')

recipe_name, calories, protein = get_recipe_info()
print(f'Recipe Info: {recipe_name}, Calories: {calories}, Protein: {protein}')

user_name = get_user_name(1)
if user_name:
    print(f'User Name: {user_name}')
else:
    print('User not found')

# Class from helpers.py
recipe = Recipe(
    name="Chicken Salad",
    calories=350,
    protein=30
)
print('class Recipe:', recipe.name)
print('class Recipe:', recipe.get_info())