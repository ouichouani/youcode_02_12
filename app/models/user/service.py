
from app.models.user.repository import UserRepos
from app.models.user.model import User
from config.security import create_token , decode_token , check_password , hash_password

class UserService : 

    def __init__ (self , repo:UserRepos) :
        self.repo = repo

    def me(self , token) :
        try : 
            payload = decode_token(token=token)
        except :
            print("can't decode the jwt token")
            raise

        user = self.repo.get_by_id(payload.id)
        if not user : 
            return {"message" : "user not found" , "status_code" : 404}
        
        return {"message" : "fetch with success" , "status_code" : 200 , "user" : user}

    def login(self , data) :
        user = self.repo.get_by_email(data.email)
        if not user : 
            return {"message" : "email or password is not correct"}

        if not check_password(data.password , user.password) :
            return {"message" : "email or password is not correct"}

        return {"content" : "login with success" , "user" : user}

    def register(self , data) :
        # verification de data


        hashed_password = hash_password(data.password)
        user = User(email = data.email , password = hashed_password)
        self.repo.create(user)
        token = create_token()
        return {"message" : "user created with succes" , "user" : user , "token" : token}
