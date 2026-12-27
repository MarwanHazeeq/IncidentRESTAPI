import main
import pytest
from fastapi.testclient import TestClient

client = TestClient(main.app)


# test function for creating a ticket
def test_create_ticket():
	response = client.post("/tickets", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "open",
		"severity": "high",
	})
	assert response.status_code == 200
	assert response.json()["title"] == "Investigate alert"

#test function for retrieving a ticket
def test_get_ticket():
	response = client.post("/tickets", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "open",
		"severity": "high",
	})
	ticket_id = response.json()["id"]
	response = client.get(f"/tickets/{ticket_id}")
	assert response.status_code == 200
	assert response.json()["title"] == "Investigate alert"


#test function for updating a ticket
def test_update_ticket():
	response = client.post("/tickets", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "open",
		"severity": "high",
	})
	ticket_id = response.json()["id"]
	response = client.put(f"/tickets/{ticket_id}", json={
		"title": "Investigate alert updated",
		"description": "Review the suspicious login updated",
		"status": "closed",
		"severity": "medium",
	})
	assert response.status_code == 200

#test function for status and severity values, ensuring they are valid
def test_status_and_severity_values():
	response = client.post("/tickets", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "open",
		"severity": "high",
	})
	ticket_id = response.json()["id"]
	response = client.put(f"/tickets/{ticket_id}", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "banana",
		"severity": "poop",
	})
	assert response.status_code == 422

#test function for deleting a ticket
def test_delete_ticket():
	response = client.post("/tickets", json={
		"title": "Investigate alert",
		"description": "Review the suspicious login",
		"status": "open",
		"severity": "high",
	})
	ticket_id = response.json()["id"]
	response = client.delete(f"/tickets/{ticket_id}")
	assert response.status_code == 200
	response = client.get(f"/tickets/{ticket_id}")
	assert response.status_code == 404
