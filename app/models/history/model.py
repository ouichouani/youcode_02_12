# queries : id, user_id, question, answer, created_at.
# users : id,  email(unique), hashed_password, is_active, created_at.
from config.database import Base
from datetime import datetime
from sqlalchemy import String , ForeignKey , DateTime , func
from sqlalchemy.orm import Mapped , mapped_column

class History(Base) :
    __tablename__ = "queries" 
    id : Mapped[int] = mapped_column(primary_key=True )
    user_id : Mapped[int] = mapped_column(ForeignKey('users.id') ,nullable=False , index=True )
    question : Mapped[str] = mapped_column(String , nullable=False)
    answer : Mapped[str] = mapped_column(String , nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_default=func.now() , nullable=False)