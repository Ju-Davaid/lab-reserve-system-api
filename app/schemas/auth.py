from pydantic import BaseModel, ConfigDict


class LoginRequest(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    role: int
    avatar: str | None
    phone: str | None
    email: str | None
    model_config = ConfigDict(from_attributes=True)
