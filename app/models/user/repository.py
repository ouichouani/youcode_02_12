from sqlalchemy.orm import Session
from app.models.user.model import User


class UserRepos : 
    def __init__(self , db:Session) :
        self.db = db

    def get_by_id(self , id:int) :
        user = self.db.get(id)
        return user

    def get_by_email(email:str) : 
        ...

    def create(user:User) :
        ...