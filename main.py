from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from typing import Literal

class TicketCreate(BaseModel):
    title: str
    description: str | None = None
    status: Literal["open", "in_progress", "closed"]
    severity: Literal["low", "medium", "high", "critical"]

class Ticket(TicketCreate):
    id: int

app = FastAPI()



tickets: list[Ticket] = []

next_id = 0

@app.post("/tickets", response_model=Ticket, status_code=201)
async def create_ticket(ticket_create: TicketCreate):
    global next_id
    next_id +=1
    ticket_id = next_id
    
    new_ticket = Ticket(id=ticket_id, **ticket_create.model_dump())
    tickets.append(new_ticket)
    return new_ticket
@app.get("/tickets", response_model=list[Ticket], status_code=200)
async def list_tickets():
    return tickets

@app.get("/tickets/{ticket_id}", response_model=Ticket)
async def get_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket.id == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")

@app.put("/tickets/{ticket_id}", response_model=Ticket)
async def update_ticket(ticket_id: int, ticket_update: TicketCreate):
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:
            updated_ticket = Ticket(id=ticket_id, **ticket_update.model_dump())
            tickets[index] = updated_ticket
            return updated_ticket
    raise HTTPException(status_code=404, detail="Ticket not found")

@app.delete("/tickets/{ticket_id}")
async def remove_ticket(ticket_id: int):
    for ticket in tickets:
            if ticket.id == ticket_id:
                tickets.remove(ticket)
                return {"message": "Ticket deleted"}
    raise HTTPException(status_code=404, detail="Ticket not found")