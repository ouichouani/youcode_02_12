
from datetime import datetime
from pydantic import BaseModel , Field , EmailStr , ConfigDict

class ResponseUser(BaseModel) : 
    id : int
    email : EmailStr
    is_active : bool
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)

class LoginUserInput(BaseModel) : 
    password :str = Field(min_length=8 , max_length=1000)
    email : EmailStr

class TokenResponse(BaseModel) : 
    token : str
    token_type : str = "bearer"
    model_config = ConfigDict(from_attributes=True)

class RegisterResponse(BaseModel):
    user: ResponseUser
    token: str
    token_type: str = "bearer"