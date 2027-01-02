from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from config.database import get_session

from app.models.history.schema import QueryInput , QueryOutput
from config.security import get_current_user

from app.models.history.router import router as History_Router
from app.models.user.router import router as User_Router
from app.models.history.router import get_service as get_query_service

app = FastAPI(title='Rag Chat-bot')
app.include_router(History_Router)
app.include_router(User_Router)


@app.post('/query')
def query(payload : QueryInput , query = Depends(get_query_service) , user = Depends(get_current_user) ) -> QueryOutput : 
   return query.query(payload , user.id)


@app.get('/')
def home(db:Session = Depends(get_session)) :
    db.execute(text("SELECT 1"))
    return {"response" : "home ... 🌹"}
