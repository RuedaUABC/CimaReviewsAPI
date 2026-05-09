import pytest
from tests.registered_users import ADMIN_USER, DEMO_USER

def get_auth_headers(client, user=ADMIN_USER):
    response = client.post("/api/v1/auth/login", json={
        "email": user["email"],
        "password": user["password"]
    })
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_create_report(client):
    headers = get_auth_headers(client, DEMO_USER)
    payload = {
        "reason": "Contenido inapropiado",
        "reporter_id": "will_be_overwritten",
        "reported_user_id": ADMIN_USER["id"],
        "business_id": None,
        "review_id": None
    }
    response = client.post("/api/v1/reports/", json=payload, headers=headers)
    assert response.status_code == 201
    assert response.json()["reason"] == "Contenido inapropiado"
    assert response.json()["reporter_id"] == DEMO_USER["id"]

def test_get_reports_admin(client):
    headers = get_auth_headers(client, ADMIN_USER)
    response = client.get("/api/v1/reports/", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_reports_unauthorized(client):
    headers = get_auth_headers(client, DEMO_USER)
    response = client.get("/api/v1/reports/", headers=headers)
    assert response.status_code == 403

def test_get_report(client):
    headers = get_auth_headers(client, ADMIN_USER)
    # First create a report
    payload = {
        "reason": "Contenido inapropiado",
        "reporter_id": "will_be_overwritten",
        "reported_user_id": DEMO_USER["id"],
        "business_id": None,
        "review_id": None
    }
    create_response = client.post("/api/v1/reports/", json=payload, headers=get_auth_headers(client, DEMO_USER))
    report_id = create_response.json()["id"]
    
    # Now get it
    response = client.get(f"/api/v1/reports/{report_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["id"] == report_id

def test_update_report(client):
    headers = get_auth_headers(client, ADMIN_USER)
    # First create a report
    payload = {
        "reason": "Contenido inapropiado",
        "reporter_id": "will_be_overwritten",
        "reported_user_id": DEMO_USER["id"],
        "business_id": None,
        "review_id": None
    }
    create_response = client.post("/api/v1/reports/", json=payload, headers=get_auth_headers(client, DEMO_USER))
    report_id = create_response.json()["id"]
    
    # Update it
    update_payload = {
        "status": "RESOLVED",
        "notes": "Resuelto por admin"
    }
    response = client.put(f"/api/v1/reports/{report_id}", json=update_payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["status"] == "RESOLVED"

def test_get_report_not_found(client):
    headers = get_auth_headers(client, ADMIN_USER)
    response = client.get("/api/v1/reports/99999999999999999999999999999999", headers=headers)
    assert response.status_code == 404

def test_update_report_not_found(client):
    headers = get_auth_headers(client, ADMIN_USER)
    response = client.put("/api/v1/reports/99999999999999999999999999999999", json={"status": "RESOLVED"}, headers=headers)
    assert response.status_code == 404
