from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional


class createuser(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., regex=r'^\S+@\S+\.\S+$')
    password: str = Field(..., min_length=8)
    full_name: Optional[str] = Field(None, max_length=100)
    is_active: Optional[bool] = True
    roles: Optional[List[str]] = Field(default_factory=list)

class responseuser(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    is_active: bool
    roles: List[str] = Field(default_factory=list)

model_config=ConfigDict(from_attribute=True, orm_mode=True)


class token(BaseModel):
    access_token: str
    token_type: str = "bearer"