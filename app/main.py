from fastapi import FastAPI, HTTPException, Query


#import ticket_logic
from app.schemas import TicketCreate, TicketRead, TicketStatusUpdate, CustomerRead, CustomerCreate, AgentCreate, AgentRead, CommentCreate,CommentRead, TicketUpdate

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Customer, Agent, Comment, Ticket

app = FastAPI(
    title = "Customer support Ticket API",
    description= "A learning project",
    version= "0.1.0")


#from database import Base, engine
#import models

#Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    return {"status" : "ok"}


@app.post("/tickets", response_model=TicketRead, status_code= 201)
def create_ticket(payload: TicketCreate, db: Session= Depends(get_db)):
   
    ticket = Ticket(
        customer_id = payload.customer_id,
        subject=payload.subject,
        description= payload.description,
        priority=payload.priority,
    )
    customer = db.get(Customer, payload.customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

@app.get("/tickets", response_model=list[TicketRead])
def list_tickets(status: str | None = None,
                 db: Session = Depends(get_db)):
    
    query = select(Ticket)
    if status:
        query = query.where(Ticket.status == status)

    return db.scalars(query).all()
    #return ticket_logic.list_tickets(status=status)


@app.get("/tickets/{ticket_id}", response_model=TicketRead)
def get_ticket(ticket_id: int, db: Session =Depends(get_db)):
    #ticket = ticket_logic.get_ticket(ticket_id)
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=TicketRead)
def update_ticket(ticket_id: int, payload: TicketStatusUpdate,
                  db:Session =Depends(get_db)):
    #try:
    #    ticket = ticket_logic.update_ticket_status(ticket_id, payload.status)
    #except ValueError as error:
    #    raise HTTPException(status_code=400, detail=str(error))

    ticket = db.get(Ticket, ticket_id)

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.status = payload.status
    db.commit()
    db.refresh(ticket)

    return ticket


@app.post("/customers", response_model=CustomerRead, status_code=201)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    customer = Customer(name=payload.name, email=payload.email)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

@app.post("/agents", response_model=AgentRead, status_code=201)
def create_agent(payload: AgentCreate, db: Session = Depends(get_db)):
    agent = Agent(name=payload.name, email=payload.email)
    db.add(agent)
    db.commit()
    db.refresh(agent)
    return agent


@app.post("/comments", response_model = CommentRead, status_code=201)
def create_comment(ticket_id:int, payload:CommentCreate,
                   db:Session = Depends(get_db)):

    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    comment = Comment(
        ticket_id=ticket_id,
        author_name=payload.author_name,
        body=payload.body,
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@app.patch("/tickets/{ticket_id}", response_model=TicketRead)
def update_ticket(
    ticket_id: int,
    payload: TicketUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    changes = payload.model_dump(exclude_unset=True)

    if "assigned_agent_id" in changes and changes["assigned_agent_id"] is not None:
        agent = db.get(Agent, changes["assigned_agent_id"])
        if agent is None:
            raise HTTPException(status_code=404, detail="Agent not found")

    for field, value in changes.items():
        setattr(ticket, field, value)

    db.commit()
    db.refresh(ticket)
    return ticket