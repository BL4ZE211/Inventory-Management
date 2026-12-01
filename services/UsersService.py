from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.users import User
from schema.users import UserCreated , UpdateUser , UpdatePassword
from repositories.UserRepository import UserRepository
from utils import hash_password, verify_password
import oauth
from uuid import UUID


class UsersService:

    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, user):
        existing_user = self.repo.get_user_by_email(user.email)

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"User with {user.email} already Exists"
            )

        new_user = User(**user.model_dump())
        new_user.password = hash_password(new_user.password)
        new_user = self.repo.create_user(new_user)

        return UserCreated.model_validate(new_user)

    def login(self, user):
        existing_user = self.repo.get_user_by_email(user.email)

        if existing_user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incorrect password or email"
            )

        if not verify_password(user.password, existing_user.password):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Incorrect Password or email"
            )

        jwt_token = oauth.create_jwt(data={"user_id": str(existing_user.id), "role": existing_user.role.value})

        return {"token": jwt_token, "token_type": "bearer"}

    def get_all_users(self, skip: int = 0, limit: int = 10):
        return self.repo.get_all(skip=skip, limit=limit)

    def update_user_details(self, id: UUID, updateUser: UpdateUser, user: User):

        existing_user = self.repo.get_user_by_id(id)

        if existing_user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User not found with id: {id}"
            )

        for key, value in updateUser.model_dump(exclude_unset=True).items():
            setattr(existing_user, key, value)

        updated_user = self.repo.update_user(existing_user)

        return UserCreated.model_validate(updated_user)

    def update_user_password(self , updatePassword :UpdatePassword):
        existing_user = self.repo.get_user_by_email(updatePassword.email)

        if existing_user is None :
              raise HTTPException(
                   status_code= status.HTTP_404_NOT_FOUND,
                   detail=f"user with email f{updatePassword.email} not found"
              )

        if not verify_password(updatePassword.current_password, existing_user.password):
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Incorrect Password or email"
                    )

        existing_user.password = hash_password(updatePassword.new_password)
        existing_user = self.repo.update_user(existing_user)

        return existing_user
         


    




