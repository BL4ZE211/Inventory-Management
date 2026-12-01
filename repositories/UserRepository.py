from sqlalchemy.orm import Session
from models.users import User
from uuid import UUID


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def create_user(self, user: User):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_all(self, skip: int = 0, limit: int = 10):
        return self.db.query(User).offset(skip).limit(limit).all()

    def get_user_by_id(self , id :UUID):
        return self.db.query(User).filter(User.id==id).first()

    def update_user(self , user):
        self.db.commit()
        self.db.refresh(user)
        return user

