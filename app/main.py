from fastapi import FastAPI, HTTPException, Query


import ticket_logic
from schemas import TicketCreate, TicketRead, TicketStatusUpdate

app = FastAPI(
    title = "Customer support Ticket API",
    description= "A learning project",
    version= "0.1.0")


@app.get("/health")
def health_check():
    return {"status" : "ok"}


@app.post("/tickets", status_code= 201)
def create_ticket(payload: TicketCreate):
    try:
        return ticket_logic.create_ticket(
            subject=payload.subject,
            description= payload.description,
            priority=payload.priority
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/tickets")
def list_tickets(status: str | None = Query(default=None, pattern="^(open|in_progress|resolved|closed)$")):
    return ticket_logic.list_tickets(status=status)


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    ticket = ticket_logic.get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, payload: TicketStatusUpdate):
    try:
        ticket = ticket_logic.update_ticket_status(ticket_id, payload.status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket
