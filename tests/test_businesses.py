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
