
from app.models.user.repository import UserRepos
from fastapi import HTTPException , status
from app.models.user.model import User
from config.security import create_token , decode_token , check_password , hash_password

class UserService : 

    def __init__ (self , repo:UserRepos) :
        self.repo = repo


    def login(self , data) :
        user = self.repo.get_by_email(data.email)
        if not user : 
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="user or password is invalid")
        if not check_password(data.password , user.hashed_password) :
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="user or password is invalid")
        token = create_token({"sub" :str(user.id) })
        return {"user" : user , "token" : token }

    def register(self , data) :
        user = self.repo.get_by_email(data.email)
        if user : raise HTTPException(status_code=status.HTTP_409_CONFLICT , detail="user already exists")
        hashed_password = hash_password(data.password)
        user = User(email = data.email , hashed_password = hashed_password)
        self.repo.create(user)
        token = create_token({"sub" :str(user.id)})
        return {"message" : "user created with succes" , "user" : user , "token" : token}

    