#  POST /auth/register: inscription.
#  POST /auth/login: connection and generation of a JWT token.
#  GET /auth/me: information of the logged in user.

from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from app.models.user.repository import UserRepos
from app.models.user.service import UserService
from config.database import get_session

def get_repo(db:Session = Depends(get_session)) : 
    return UserRepos(db)

def get_service(repo:Session=Depends(get_repo)) :
    return UserService(repo)

router = APIRouter(prefix="/auth" , tags=["auth"])

@router.get("/me")
def me(user:UserService = Depends(get_service)) : 
    ...

@router.post("/login")
def login(user:UserService = Depends(get_service)) : 
    ...

@router.post("/register")
def register(user:UserService = Depends(get_service)) : 
    ...