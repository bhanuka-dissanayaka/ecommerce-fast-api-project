from typing import Optional

from repositories.user_repository import UserRepository
from models import UserCreate, UserResponse, UserUpdate

class UserService:

    def __init__(self, user_repo: UserRepository):

        self.repo: UserRepository = user_repo

    def create_user(self, data: UserCreate) -> UserResponse:
        return self.repo.create(data)

    def get_user(self, user_id) -> Optional[UserResponse]:
        return self.repo.get_by_id(user_id)

    def update_user(self, user_id, data: UserUpdate) -> Optional[UserResponse]:
        return self.repo.update(data=data, user_id=user_id)

    def delete_user(self, user_id) -> bool:
        return self.repo.delete(user_id)