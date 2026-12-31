# users : id,  email(unique), hashed_password, is_active, created_at.

from config.database import Base
from datetime import datetime
from sqlalchemy import String , Boolean , DateTime , func
from sqlalchemy.orm import Mapped , mapped_column

class User(Base) : 
    __tablename__ = "users" 
    id : Mapped[int] = mapped_column(primary_key=True )
    email : Mapped[str] = mapped_column(String , unique=True , nullable=False)
    hashed_password : Mapped[str] = mapped_column(String , nullable=False)
    is_active : Mapped[bool] = mapped_column(Boolean , nullable=False , default=True)
    created_at  : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_default=func.now() , nullable=False)