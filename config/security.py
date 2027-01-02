
import jwt
from pwdlib import PasswordHash
from jwt import InvalidTokenError , ExpiredSignatureError
from datetime import datetime , timedelta , timezone
from config.setting import Setting 
from app.models.user.model import User

# imports for the get_current_user function ---------------
from fastapi.security import HTTPAuthorizationCredentials , HTTPBearer 
from fastapi import Depends , HTTPException , status
from app.models.user.repository import UserRepos
from sqlalchemy.orm import Session
from config.database import get_session
# --------------------------------------------------------

JWT_SECRET_KEY = Setting.JWT_SECRET_KEY 
JWT_HASH_ALGORITHM = Setting.JWT_HASH_ALGORITHM 
JWT_EXPIRE_MINUTES=Setting.JWT_EXPIRE_MINUTES

PWD_HACH = PasswordHash.recommended()

def create_token(payload) :
    """create a token based on a giving payload and exp duration"""
    exp = datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRE_MINUTES)
    payload.update({"exp" : exp})

    token = jwt.encode(key=JWT_SECRET_KEY , payload=payload , algorithm=JWT_HASH_ALGORITHM )
    return token
    
def decode_token(token) :
    """decode the token and return it's payload""" 
    try :
        token = jwt.decode(token , key=JWT_SECRET_KEY, algorithms=JWT_HASH_ALGORITHM )
        return token
    except ExpiredSignatureError: 
        print('the error is expired')
        raise
    except InvalidTokenError : 
        print('token is changed or invalid')
        raise

def check_password(passwoed:str , hashed_password:str)-> bool :
    """check the hached passwor if it's the same one hashed"""
    return PWD_HACH.verify(passwoed , hashed_password)
    
def hash_password(password) :
    """hash the password"""
    return PWD_HACH.hash(password=password)


security = HTTPBearer()
def get_current_user(credentials:HTTPAuthorizationCredentials = Depends(security) , db:Session = Depends(get_session)) -> User :
    # get the current user based on the token in the Bearer token 
    token = credentials.credentials
    try : 
        payload = decode_token(token=token)
    except Exception :
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    user_id = payload.get("sub")
    user = UserRepos(db).get_by_id(int(user_id))
    if not user : raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="invalid token 🥲")
    return user