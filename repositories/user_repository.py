from datetime import datetime
from typing import Dict, Optional
from models import UserResponse, UserCreate, UserUpdate

class UserRepository:

    def __init__(self):
        self.users: Dict[str, UserResponse] = {}
        self.counter: int = 1

    def create(self, user_create: UserCreate):

        user = UserResponse(
            id = self.counter,
            name=user_create.name,
            email=user_create.email,
            age=user_create.age,
            role=user_create.role,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.users[str(self.counter)] = user
        self.counter += 1

    def update(self, data: UserUpdate, user_id: str) -> Optional[UserResponse]:

        if user_id not in self.users:
            return None

        changed_val = data.model_dump(exclude_unset=True)
        changed_val["updated_at"] = datetime.now()

        updated_val : UserResponse = self.users[user_id].model_copy(update=changed_val)
        return updated_val

    def get_by_id(self, user_id):
        return self.users.get(user_id)

    def delete(self, user_id) -> bool:
        if user_id not in self.users:
            return False

        del self.users[user_id]
        return True

