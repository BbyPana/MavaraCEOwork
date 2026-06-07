from fastapi import APIRouter
from models.query import RegisterRequest, RegisterResponse
from db.keys import create_api_key

router = APIRouter()


@router.post("/keys/register", response_model=RegisterResponse)
async def register_key(request: RegisterRequest):
    result = create_api_key(
        email=request.email,
        name=request.name,
        affiliation=request.affiliation,
        intended_use=request.intended_use,
    )
    return RegisterResponse(
        api_key=result["api_key"],
        email=result["email"],
        name=result["name"],
        message="API key created successfully. Store it securely — it cannot be retrieved later.",
    )
