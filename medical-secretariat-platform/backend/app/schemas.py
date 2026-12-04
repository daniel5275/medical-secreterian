from pydantic import BaseModel


class UserCreate(BaseModel):
    email: str
    username: str
    full_name: str | None = None
    password: str


class UserRead(BaseModel):
    id: int
    email: str
    username: str
    full_name: str | None = None
    is_active: bool
    is_superuser: bool

    class Config:
        orm_mode = True
