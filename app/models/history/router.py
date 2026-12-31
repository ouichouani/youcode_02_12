#  POST /query: send a question and retrieve an answer.
#  GET /history: view the user's history.
#  GET /history/{id}: retrieve a question and its answer by identifier.


from fastapi import APIRouter , Depends 
from sqlalchemy.orm import Session
from app.models.history.repository import HistoryRepo
from app.models.history.service import HistoryService
from config.database import get_session

def get_repo(db:Session = Depends(get_session)) : 
    return HistoryRepo(db)

def get_service(repo:HistoryRepo=Depends(get_repo)) :
    return HistoryService(repo)

router = APIRouter(prefix="/history" , tags=["history"])

@router.get("/")
def me(history:HistoryService = Depends(get_service)) : 
    ...

@router.get("/{id}")
def login(history:HistoryService = Depends(get_service)) : 
    ...

