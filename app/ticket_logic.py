from datetime import datetime, timezone

tickets = []
next_ticket_id =1

VALID_STATUSES = {"open", "inprogress", "resolved", "closed"}
VALID_PRIORITIES = {"low", "normal", "high"}

def create_ticket(subject: str, description: str, priority:str = "normal") -> dict:
    global next_ticket_id

    if not subject.strip():
        raise ValueError("Subject is required")

    if not description.strip():
        raise ValueError("Description required")

    if priority not in VALID_PRIORITIES:
        raise ValueError(f"Priority must be one of: {','.join(sorted(VALID_PRIORITIES))}")


    ticket = {
        "id" : next_ticket_id,
        "subject" : subject.strip(),
        "description" : description.strip(),
        "status" : "open",
        "priority" : priority,
        "created_at" :datetime.now(timezone.utc).isoformat()
        
    }

    tickets.append(ticket)

    next_ticket_id +=1

    return ticket


def list_tickets(status:str | None= None) -> list[dict]:
    if status is not None and status not in VALID_STATUSES:
        raise ValueError(f"Status must be one of : {','.join(sorted(VALID_STATUSES))}")

    if status is None:
        return tickets.copy()

    return [ticket for ticket in tickets if tickets["status"] == status]


def get_ticket(ticket_id : int) -> dict | None:
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def update_ticket_status(ticket_id: int, status:str) -> dict|None:
    if status not in VALID_STATUSES:
        raise ValueError(f"Status must be one of: {','.join(sorted(VALID_STATUSES))}")

    ticket = get_ticket(ticket_id)
    if ticket is None:
        return None

    ticket["status"] = status
    return ticket


