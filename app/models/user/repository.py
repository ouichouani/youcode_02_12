from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user.model import User


class UserRepos : 
    def __init__(self , db:Session) :
        self.db = db

    def get_by_id(self , id:int) -> User:
        user = self.db.get(User , id)
        return user

    def get_by_email(self , email:str) : 
        stm = select(User).where(User.email == email)
        return self.db.scalar(stm)
    
    def create(self , user:User) :
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        self.db.flush
        return user