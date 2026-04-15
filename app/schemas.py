from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class AgentRequest(BaseModel):
    prompt: str

class AgentResponse(BaseModel):
    response: str
    created_at: datetime

    class Config:
        from_attributes = True
