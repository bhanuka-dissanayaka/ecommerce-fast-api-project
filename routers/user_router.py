from fastapi import APIRouter
from starlette import status

from models import UserCreate, UserResponse, UserUpdate
from services.user_service import UserService
from repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["User"])

user_service = UserService(user_repo=UserRepository())

@router.post("/",response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate) -> UserResponse:
    return user_service.create_user(data=user)

@router.get("/{user_id}")
def delete_user(user_id: str):
    return user_service.delete_user(user_id)

@router.delete("/{user_id}")
def delete_user(user_id: str):
    return user_service.delete_user(user_id=user_id)

@router.patch("/{user_id}")
def update_user(user_id: str, data: UserUpdate):
    return user_service.update_user(user_id, data)