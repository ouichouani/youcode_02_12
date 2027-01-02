#  POST /query: send a question and retrieve an answer.
#  GET /history: view the user's history.
#  GET /history/{id}: retrieve a question and its answer by identifier.


from fastapi import APIRouter , Depends 
from sqlalchemy.orm import Session
from app.models.history.repository import HistoryRepo
from app.models.history.service import HistoryService
from config.database import get_session
from app.models.history.schema import HistoryOutput
from config.security import get_current_user

def get_repo(db:Session = Depends(get_session)) : 
    return HistoryRepo(db)

def get_service(repo:HistoryRepo=Depends(get_repo)) :
    return HistoryService(repo)

router = APIRouter(prefix="/history" , tags=["history"])

@router.get("/")
def index_history(history:HistoryService = Depends(get_service) , user = Depends(get_current_user))-> list[HistoryOutput] | None : 
    return history.index(int(user.id))

@router.get("/{id}")
def show_history(id:int , history:HistoryService = Depends(get_service)) -> HistoryOutput | None : 
    return history.find(id)

