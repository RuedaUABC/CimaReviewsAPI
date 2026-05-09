import pytest
import uuid
import sqlite3
from typing import Dict

# Helper for testing db access
def get_refresh_token_from_db(user_id: str) -> str:
    conn = sqlite3.connect('cimareviews.db')
    cursor = conn.cursor()
    cursor.execute("SELECT refresh_token FROM sessions WHERE user_id = ? ORDER BY created_at DESC LIMIT 1", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else ""

@pytest.fixture(scope="module")
def test_user_data() -> Dict[str, str]:
    """Provides unique user data for testing to avoid database conflicts."""
    random_id = uuid.uuid4().hex[:8]
    return {
        "name": "Pytest User",
        "email": f"pytest_{random_id}@example.com",
        "password": "StrongPassword123!"
    }

def test_register_success(client, test_user_data):
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["name"] == test_user_data["name"]
    assert data["email"] == test_user_data["email"]

def test_register_duplicate(client, test_user_data):
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 400
    assert "ya está registrado" in response.json()["detail"].lower()

def test_login_success(client, test_user_data):
    login_data = {
        "email": test_user_data["email"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "user" in data
    assert data["user"]["email"] == test_user_data["email"]

def test_login_invalid_credentials(client, test_user_data):
    login_data = {
        "email": test_user_data["email"],
        "password": "WrongPassword!"
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciales incorrectas"

def test_refresh_success(client, test_user_data):
    # First login to get a valid user_id
    login_data = {"email": test_user_data["email"], "password": test_user_data["password"]}
    login_response = client.post("/api/v1/auth/login", json=login_data)
    user_id = login_response.json()["user"]["id"]
    
    # Extract refresh_token from DB directly
    refresh_token = get_refresh_token_from_db(user_id)
    assert refresh_token != ""
    
    # Try refresh
    response = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_token})
    assert response.status_code == 200
    assert "token" in response.json()

def test_refresh_invalid_token(client):
    response = client.post("/api/v1/auth/refresh", json={"refresh_token": "invalid_token_string"})
    assert response.status_code == 401

def test_change_password(client, test_user_data):
    # Authenticate
    login_data = {"email": test_user_data["email"], "password": test_user_data["password"]}
    login_response = client.post("/api/v1/auth/login", json=login_data)
    token = login_response.json()["token"]
    
    headers = {"Authorization": f"Bearer {token}"}
    change_data = {
        "current_password": test_user_data["password"],
        "new_password": "NewStrongPassword123!"
    }
    response = client.post("/api/v1/auth/change-password", headers=headers, json=change_data)
    # The endpoint is currently a dummy that returns 200 message
    assert response.status_code == 200

def test_forgot_password(client, test_user_data):
    response = client.post("/api/v1/auth/forgot-password", json={"email": test_user_data["email"]})
    # The endpoint is currently a dummy that returns 200 message
    assert response.status_code == 200

def test_logout(client, test_user_data):
    # Authenticate
    login_data = {"email": test_user_data["email"], "password": test_user_data["password"]}
    login_response = client.post("/api/v1/auth/login", json=login_data)
    token = login_response.json()["token"]
    
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/api/v1/auth/logout", headers=headers)
    assert response.status_code == 200
