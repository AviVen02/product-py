from pydantic import BaseModel
from pydantic import EmailStr


class UserCreate(BaseModel):

    username: str

    email: str

    password: str

    role: str = "USER"


class UserLogin(BaseModel):

    username: str

    password: str