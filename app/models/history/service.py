from app.models.history.model import History
from app.models.history.repository import HistoryRepo
from config.security import get_current_user
from app.rag.pipline import ask_question
from fastapi import HTTPException , status

class HistoryService : 
    def __init__(self , repo : HistoryRepo) : 
        self.repo = repo

    def index(self , id:int) : 
        return self.repo.all(int(id))

    def find(self , id:int) : 
        return self.repo.get_by_id(id)

    def query(self , payload , user_id : int) : 
        try : answer = ask_question(payload.question , 4)
        except : return HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR , detail="faild to get the response form the model 🥲")

        history = History(
            user_id = user_id ,
            question = payload.question ,
            answer = answer
        )
        self.repo.create(history)
        return history