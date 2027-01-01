#  POST /auth/register: inscription.
#  POST /auth/login: connection and generation of a JWT token.
#  GET /auth/me: information of the logged in user.
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from config.security import decode_token

from fastapi import APIRouter , Depends , status , HTTPException 
from sqlalchemy.orm import Session
from app.models.user.repository import UserRepos
from app.models.user.service import UserService
from config.database import get_session
from app.models.user.schema import TokenResponse , LoginUserInput , ResponseUser , RegisterResponse

def get_repo(db:Session = Depends(get_session)) : 
    return UserRepos(db)

def get_service(repo:UserRepos=Depends(get_repo)) :
    return UserService(repo)

security = HTTPBearer()

def get_current_user(credentials:HTTPAuthorizationCredentials = Depends(security) , repo:UserRepos = Depends(get_repo)) :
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
    user = repo.get_by_id(user_id)
    if not user : raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="invalid token 🥲")
    return user




router = APIRouter(prefix="/auth" , tags=["auth"])

@router.get("/me" , response_model=ResponseUser)
def me(current_user = Depends(get_current_user)) -> ResponseUser: 
    return current_user

@router.post("/login" , response_model=TokenResponse)
def login( payload:LoginUserInput , user:UserService = Depends(get_service)) : 
    return user.login(payload)

@router.post("/register" , response_model=RegisterResponse)
def register(payload:LoginUserInput , user:UserService = Depends(get_service)) -> RegisterResponse : 
    return user.register(payload)

