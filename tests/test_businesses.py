import pytest
import uuid
from tests.registered_users import DEMO_USER

def get_auth_headers(client):
    response = client.post("/api/v1/auth/login", json={
        "email": DEMO_USER["email"],
        "password": DEMO_USER["password"]
    })
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_businesses(client):
    response = client.get("/api/v1/businesses/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_nearby_businesses(client):
    # Guadalajara coords from seed
    response = client.get("/api/v1/businesses/nearby?lat=20.6&lng=-103.3&radius=50")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    if len(response.json()) > 0:
        assert "distance_km" in response.json()[0]

def test_get_business(client):
    # ID from seed: 33333333333333333333333333333333
    biz_id = "33333333333333333333333333333333"
    response = client.get(f"/api/v1/businesses/{biz_id}")
    assert response.status_code == 200
    assert response.json()["id"] == biz_id
    assert "products" in response.json()
    assert "reviews" in response.json()

def test_create_business(client):
    headers = get_auth_headers(client)
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "name": f"New Test Business {unique_id}",
        "owner_id": "will_be_overwritten",
        "location": {"lat": 19.0, "lng": -99.0},
        "categories": ["PIZZA", "ITALIANA"],
        "description": "Test description"
    }
    response = client.post("/api/v1/businesses/", json=payload, headers=headers)
    assert response.status_code == 201
    assert response.json()["name"] == f"New Test Business {unique_id}"
    assert response.json()["owner_id"] == DEMO_USER["id"]

def test_search_businesses(client):
    response = client.get("/api/v1/businesses/search?q=Pizza")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_business(client):
    headers = get_auth_headers(client)
    # First create a business
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "name": f"Test Business {unique_id}",
        "owner_id": "will_be_overwritten",
        "location": {"lat": 19.0, "lng": -99.0},
        "categories": ["PIZZA"],
        "description": "Test description"
    }
    create_response = client.post("/api/v1/businesses/", json=payload, headers=headers)
    business_id = create_response.json()["id"]
    
    # Now update it
    update_payload = {
        "name": f"Updated Business {unique_id}",
        "description": "Updated description"
    }
    response = client.put(f"/api/v1/businesses/{business_id}", json=update_payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["name"] == f"Updated Business {unique_id}"
    assert response.json()["description"] == "Updated description"

def test_delete_business(client):
    headers = get_auth_headers(client)
    # First create a business
    unique_id = uuid.uuid4().hex[:6]
    payload = {
        "name": f"Test Business {unique_id}",
        "owner_id": "will_be_overwritten",
        "location": {"lat": 19.0, "lng": -99.0},
        "categories": ["PIZZA"],
        "description": "Test description"
    }
    create_response = client.post("/api/v1/businesses/", json=payload, headers=headers)
    business_id = create_response.json()["id"]
    
    # Now delete it
    response = client.delete(f"/api/v1/businesses/{business_id}", headers=headers)
    assert response.status_code == 204

def test_get_business_not_found(client):
    response = client.get("/api/v1/businesses/99999999999999999999999999999999")
    assert response.status_code == 404

def test_update_business_not_found(client):
    headers = get_auth_headers(client)
    response = client.put("/api/v1/businesses/99999999999999999999999999999999", json={"name": "Test"}, headers=headers)
    assert response.status_code == 404

def test_delete_business_not_found(client):
    headers = get_auth_headers(client)
    response = client.delete("/api/v1/businesses/99999999999999999999999999999999", headers=headers)
    assert response.status_code == 404
