from fastapi import FastAPI
from pydantic import BaseModel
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

@app.post("/tickets", response_model=Ticket, status_code=201)
async def create_ticket(ticket_create: TicketCreate):
    ticket_id = len(tickets) + 1
    new_ticket = Ticket(id=ticket_id, **ticket_create.model_dump())
    tickets.append(new_ticket)
    return new_ticket
@app.get("/tickets", response_model=list[Ticket], status_code=200)
async def list_tickets():
    return tickets
