from pydantic import BaseModel, Field


class RecipeSearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    limit: int = Field(default=3, ge=1, le=20)


class RecipeSearchResult(BaseModel):
    id: str
    name: str
    calories: int
    protein: int
    cooking_time: int
    distance: float
    description: str


class RecipeSearchResponse(BaseModel):
    query: str
    results: list[RecipeSearchResult]
    total: int