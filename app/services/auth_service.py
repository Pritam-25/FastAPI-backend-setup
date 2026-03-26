from fastapi import HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.user_model import User
from app.repository.user_repo import UserRepository


class AuthService:
    def __init__(self, session: AsyncSession):
        self.user_repo = UserRepository(session)

    async def register_user(self, username: str, email: str, password: str) -> User:
        # Check if user with the same email already exists
        existing_user = await self.user_repo.get_user_by_email(email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        # Create new user
        new_user = User(username=username, email=email, password=password)
        return await self.user_repo.create_user(new_user)
