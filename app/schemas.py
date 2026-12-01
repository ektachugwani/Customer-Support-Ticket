from pydantic import BaseModel, Field
from datetime import datetime

class TicketCreate(BaseModel):
    subject:str = Field(min_length=1, max_length=200)
    description:str = Field(min_length=1)
    priority:str = Field(default= "normal", pattern="^(low|normal|high)$")


class TicketStatusUpdate(BaseModel):
    status:str = Field(pattern="^(open| in_progress|resolved|closed)$")


class TicketRead(BaseModel):
    id: int
    subject: str
    description: str
    status: str
    priority: str
    created_at: datetime