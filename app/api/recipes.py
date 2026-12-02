from fastapi import APIRouter, HTTPException

from app.schemas.recipe import (
    RecipeSearchRequest,
    RecipeSearchResponse,
)
from app.services.recipe_search_service import RecipeSearchService


router = APIRouter(
    prefix="/recipes",
    tags=["Recipes"]
)

recipe_search_service = RecipeSearchService()


@router.post("/search", response_model=RecipeSearchResponse)
async def search_recipes(request: RecipeSearchRequest):
    try:
        results = recipe_search_service.search(
            query=request.query,
            limit=request.limit
        )

        return RecipeSearchResponse(
            query=request.query,
            results=results,
            total=len(results)
        )

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Recipe search service is unavailable: {error}"
        )
    