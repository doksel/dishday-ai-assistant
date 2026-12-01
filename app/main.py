
from fastapi import FastAPI
from app.utils.helpers import calculate_calories, format_recipe_name, search_recipes
from app.utils.helpers import get_recipe_info, get_user_name

app = FastAPI(
    title="Dishday AI Assistant",
    description="AI backend with RAG",
    version="0.1.0"
)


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

recipe = format_recipe_name(" Chicken with broccoli ")
print(f'Recipe: {recipe}')

calories = calculate_calories(
    protein=30,
    carbs=40,
    fat=15
)
print(f'Calories: {calories}')

search_limit = search_recipes()
print(f'Search limit (default): {search_limit}')
search_limit = search_recipes(20)
print(f'Search limit (20): {search_limit}')

recipe_name, calories, protein = get_recipe_info()
print(f'Recipe Info: {recipe_name}, Calories: {calories}, Protein: {protein}')

user_name = get_user_name(1)
if user_name:
    print(f'User Name: {user_name}')
else:
    print('User not found')
