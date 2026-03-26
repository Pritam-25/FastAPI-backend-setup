from fastapi import APIRouter


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users_placeholder():
    return {"message": "Users endpoint is ready"}
