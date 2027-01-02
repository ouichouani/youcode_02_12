
from sqlalchemy import Select
from app.models.history.model import History
from sqlalchemy.orm import Session

class HistoryRepo :
    def __init__ (self , db:Session) : 
        self.db = db

    def all(self , user_id:int) : 
        stm = Select(History).where(user_id == user_id)
        records = self.db.scalars(statement=stm)
        return records

    def get_by_id(self , id:int) : 
        record =  self.db.get(History , id)
        return record
    
    def create(self , record : History) : 
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)
        self.db.flush
        return record