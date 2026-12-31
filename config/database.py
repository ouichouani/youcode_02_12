
from sqlalchemy.orm import DeclarativeBase , sessionmaker
from sqlalchemy import create_engine 
from config.setting import Setting

class Base(DeclarativeBase) : ...

ENGINE = create_engine(Setting.DATABASE_URL)
SESSION = sessionmaker(bind=ENGINE , autocommit=False , autoflush=False )

def get_session() : 
    db = SESSION()
    try : 
        yield db
    except :
        print("session creation faild")
        raise
    finally :
        db.close()
    