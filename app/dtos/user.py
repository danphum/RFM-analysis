from pydantic import BaseModel, ConfigDict,Field


class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    username:str = Field(...,min_length=3,max_length=20,pattern=r"^[a-zA-Z0-9_]+$")
    password:str = Field(...,min_length=8,max_length=128)

class UserAuth(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=1, max_length=128)

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    username:str