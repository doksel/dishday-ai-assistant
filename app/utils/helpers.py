# FUNCTIONS

def format_recipe_name(name: str) -> str:
    return name.strip().title()

def calculate_calories(
    protein: float,
    carbs: float,
    fat: float
) -> float:

    return protein * 4 + carbs * 4 + fat * 9

def search_recipes(limit: int = 10) -> int:
    return limit

def get_recipe_info():
    return "Chicken Salad", 350, 30

def get_user_name(user_id: int) -> str | None:

    if user_id == 1:
        return "Andrii"

    return None
