from pydantic import Field , BaseModel , ConfigDict
from datetime import datetime

class QueryInput(BaseModel) : 
    question :str = Field()

class QueryOutput(BaseModel) : 
    answer : str
    model_config = ConfigDict(from_attributes=True)

class HistoryInput(BaseModel) : 
    question :str =  Field()
    answer : str = Field()
    user_id : str = Field()

class HistoryOutput(BaseModel): 
    id : int 
    question : str
    answer : str
    user_id : int
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)