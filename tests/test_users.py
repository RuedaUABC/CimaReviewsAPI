import pytest
import uuid
from tests.registered_users import ADMIN_USER

def test_get_admin_profile(client):
    """Prueba obtener el perfil del usuario admin"""
    headers = get_auth_headers(client, ADMIN_USER["email"], ADMIN_USER["password"])
    
    # Get profile
    response = client.get("/api/v1/users/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == ADMIN_USER["email"]

def get_auth_headers(client, email, password):
    # Register
    client.post("/api/v1/auth/register", json={
        "name": "Test User",
        "email": email,
        "password": password
    })
    # Login
    response = client.post("/api/v1/auth/login", json={
        "email": email,
        "password": password
    })
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_me(client):
    email = f"test_{uuid.uuid4().hex}@example.com"
    headers = get_auth_headers(client, email, "password123")
    
    response = client.get("/api/v1/users/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == email

def test_update_me(client):
    email = f"test_{uuid.uuid4().hex}@example.com"
    headers = get_auth_headers(client, email, "password123")
    
    response = client.put("/api/v1/users/me", headers=headers, json={
        "name": "Updated Name"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Name"

def test_get_user(client):
    # First create a user to get their ID
    email = f"test_{uuid.uuid4().hex}@example.com"
    reg_response = client.post("/api/v1/auth/register", json={
        "name": "Target User",
        "email": email,
        "password": "password123"
    })
    user_id = reg_response.json()["id"]
    
    # Now get that user
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id
    assert response.json()["name"] == "Target User"

def test_list_users(client):
    email = f"test_{uuid.uuid4().hex}@example.com"
    headers = get_auth_headers(client, email, "password123")
    
    response = client.get("/api/v1/users/", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_user_not_found(client):
    response = client.get("/api/v1/users/99999999999999999999999999999999")
    assert response.status_code == 404
