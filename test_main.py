import main
import pytest
from fastapi.testclient import TestClient
client = TestClient(main.app)


# test function for creating a ticket
def test_create_ticket():
	ticket = {
		"title": 'malicious login',
			"description": 'test',
			"status": "open",
			"severity": "low"
	}
	response=client.post("/tickets", json = ticket)
	data = response.json()
	assert data.items() >= ticket.items()
	assert response.status_code == 201

#test function for retrieving ticket
def test_get_ticket():
	ticket = {
			"title": 'malicious login',
				"description": 'test',
				"status": "open",
				"severity": "low"
		}
	response=client.post("/tickets", json = ticket)
	data = response.json()
	ticket_id = data["id"]
	fetched_ticket = client.get(f"/tickets/{ticket_id}")
	assert fetched_ticket.status_code == 200
	assert fetched_ticket.json() == data

#test function for updating a ticket
def test_update_ticket():
	ticket = {
				"title": 'malicious login',
					"description": 'test',
					"status": "open",
					"severity": "low"
			}
	response=client.post("/tickets", json = ticket)
	data = response.json()
	ticket_id = data["id"]
	updated_ticket = client.put(f"/tickets/{ticket_id}", json= {**ticket, "description": "day2"})
	assert updated_ticket.status_code == 200
	assert updated_ticket.json()['description'] == "day2"
	fetched_ticket = client.get(f"/tickets/{ticket_id}")
	assert fetched_ticket.json()['description'] == 'day2'

#test function to verify allowed data values
def test_status_severity_ticket():
	ticket = {
					"title": 'malicious login',
						"description": 'test',
						"status": "open",
						"severity": "low"
				}
	response=client.post("/tickets", json = ticket)
	data = response.json()
	ticket_id = data["id"]
	updated_ticket_sev = client.put(f"/tickets/{ticket_id}", json= {**ticket, "severity": "hi"})
	assert updated_ticket_sev.status_code == 422
	fetched_ticket_sev = client.get(f"/tickets/{ticket_id}")
	assert fetched_ticket_sev.json()['severity'] == 'low'
	updated_ticket_stat = client.put(f"/tickets/{ticket_id}", json= {**ticket, "status": "pop"})
	assert updated_ticket_stat.status_code == 422
	fetched_ticket_stat = client.get(f"/tickets/{ticket_id}")
	assert fetched_ticket_stat.json()['status'] == 'open'

#test function for removing ticket
def test_delete_ticket():
	ticket = {
						"title": 'suspicious sign-in',
							"description": 'test',
							"status": "open",
							"severity": "medium"
					}
	response=client.post("/tickets", json = ticket)
	data = response.json()
	ticket_id = data["id"]
	delete_ticket = client.delete(f"/tickets/{ticket_id}")
	assert delete_ticket.status_code == 200
	fetched_ticket = client.get(f"/tickets/{ticket_id}")
	assert fetched_ticket.status_code == 404

