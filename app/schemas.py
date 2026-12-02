from pydantic import BaseModel, Field
from datetime import datetime

class CustomerCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    email: str = Field(min_length=3, max_length=320)


class CustomerRead(BaseModel):
    id: int
    name: str
    email: str


class AgentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    email: str = Field(min_length=3, max_length=320)


class AgentRead(BaseModel):
    id: int
    name: str
    email: str


class TicketCreate(BaseModel):
    customer_id:int
    subject:str = Field(min_length=1, max_length=200)
    description:str = Field(min_length=1)
    priority:str = Field(default= "normal", pattern="^(low|normal|high)$")


class TicketStatusUpdate(BaseModel):
    status:str|None = Field(pattern="^(open| in_progress|resolved|closed)$")
    priority:str| None = Field(default=None, pattern ="^(low|normal|high)$")
    assigned_agent_id: int|None = None

class TicketRead(BaseModel):
    id: int
    subject: str
    description: str
    status: str
    priority: str
    created_at: datetime

class TicketUpdate(BaseModel):
    status: str | None = Field(default=None, pattern="^(open|in_progress|resolved|closed)$")
    priority: str | None = Field(default=None, pattern="^(low|normal|high)$")
    assigned_agent_id: int | None = None

class CommentCreate(BaseModel):
    author_name: str = Field(min_length=1, max_length=200)
    body: str = Field(min_length=1)


class CommentRead(BaseModel):
    id: int
    ticket_id: int
    author_name: str
    body: str
    created_at: datetime