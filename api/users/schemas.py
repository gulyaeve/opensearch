from pydantic import BaseModel


class UserRegScheme(BaseModel):
    name: str
    surname: str
    login: str
    password: str