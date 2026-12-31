from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from config.database import get_session

from app.models.history.router import router as History_Router
from app.models.user.router import router as User_Router

app = FastAPI(title='Rag Chat-bot')
app.include_router(History_Router)
app.include_router(User_Router)

@app.post('/query')
def query() : 
    """send a query"""
    ...


@app.get('/')
def home(db:Session = Depends(get_session)) :
    db.execute(text("SELECT 1"))
    return {"response" : "home ... 🌹"}
