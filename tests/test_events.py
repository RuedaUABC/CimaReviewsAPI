import pytest
import uuid
from tests.registered_users import ADMIN_USER

def get_auth_headers(client):
    response = client.post("/api/v1/auth/login", json={
        "email": ADMIN_USER["email"],
        "password": ADMIN_USER["password"]
    })
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_events(client):
    response = client.get("/api/v1/events/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_event(client):
    headers = get_auth_headers(client)
    biz_id = "33333333333333333333333333333333"
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "title": f"Fiesta de Tacos {unique_id}",
        "description": "Una gran fiesta con muchos tacos",
        "date": "2026-05-20T18:00:00Z",
        "business_ids": [biz_id],
        "image_url": "http://example.com/fiesta.jpg"
    }
    response = client.post("/api/v1/events/", json=payload, headers=headers)
    assert response.status_code == 201
    assert response.json()["title"] == f"Fiesta de Tacos {unique_id}"
    assert biz_id in response.json()["business_ids"]

def test_get_event(client):
    headers = get_auth_headers(client)
    # Create one first
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "title": f"Evento Temporal {unique_id}",
        "description": "Para buscar",
        "date": "2026-06-01T10:00:00Z",
        "business_ids": [],
        "image_url": "http://example.com/temp.jpg"
    }
    res = client.post("/api/v1/events/", json=payload, headers=headers)
    evt_id = res.json()["id"]
    
    response = client.get(f"/api/v1/events/{evt_id}")
    assert response.status_code == 200
    assert response.json()["id"] == evt_id
    assert response.json()["title"] == f"Evento Temporal {unique_id}"

def test_update_event(client):
    headers = get_auth_headers(client)
    # Create one first
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "title": f"Evento Original {unique_id}",
        "description": "Descripción original",
        "date": "2026-06-01T10:00:00Z",
        "business_ids": [],
        "image_url": "http://example.com/original.jpg"
    }
    res = client.post("/api/v1/events/", json=payload, headers=headers)
    evt_id = res.json()["id"]
    
    # Update it
    update_payload = {
        "title": f"Evento Actualizado {unique_id}",
        "description": "Descripción actualizada"
    }
    response = client.put(f"/api/v1/events/{evt_id}", json=update_payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["title"] == f"Evento Actualizado {unique_id}"
    assert response.json()["description"] == "Descripción actualizada"

def test_delete_event(client):
    headers = get_auth_headers(client)
    # Create one first
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "title": f"Evento a Borrar {unique_id}",
        "description": "Será borrado",
        "date": "2026-06-01T10:00:00Z",
        "business_ids": [],
        "image_url": "http://example.com/delete.jpg"
    }
    res = client.post("/api/v1/events/", json=payload, headers=headers)
    evt_id = res.json()["id"]
    
    # Delete it
    response = client.delete(f"/api/v1/events/{evt_id}", headers=headers)
    assert response.status_code == 204

def test_get_event_not_found(client):
    response = client.get("/api/v1/events/99999999999999999999999999999999")
    assert response.status_code == 404

def test_update_event_not_found(client):
    headers = get_auth_headers(client)
    response = client.put("/api/v1/events/99999999999999999999999999999999", json={"title": "Test"}, headers=headers)
    assert response.status_code == 404

def test_delete_event_not_found(client):
    headers = get_auth_headers(client)
    response = client.delete("/api/v1/events/99999999999999999999999999999999", headers=headers)
    assert response.status_code == 404
