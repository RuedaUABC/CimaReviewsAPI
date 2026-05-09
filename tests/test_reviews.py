import pytest
from tests.registered_users import DEMO_USER

def get_auth_headers(client):
    response = client.post("/api/v1/auth/login", json={
        "email": DEMO_USER["email"],
        "password": DEMO_USER["password"]
    })
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def clean_reviews(business_id, user_id):
    from database.db_sqlite import get_db_cursor
    with get_db_cursor() as cur:
        cur.execute("DELETE FROM reviews WHERE business_id = ? AND user_id = ?", (business_id, user_id))

def test_create_review(client):
    headers = get_auth_headers(client)
    # Business ID from seed
    biz_id = "33333333333333333333333333333333"
    clean_reviews(biz_id, DEMO_USER["id"])
    payload = {
        "business_id": biz_id,
        "rating": 5.0,
        "comment": "Increíble comida, volveré pronto",
        "images": ["http://example.com/img.jpg"]
    }
    response = client.post("/api/v1/reviews/", json=payload, headers=headers)
    assert response.status_code == 201
    assert response.json()["comment"] == "Increíble comida, volveré pronto"
    assert response.json()["business_id"] == biz_id
    assert response.json()["user_id"] == DEMO_USER["id"]

def test_get_business_reviews(client):
    biz_id = "33333333333333333333333333333333"
    response = client.get(f"/api/v1/reviews/business/{biz_id}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_delete_review(client):
    headers = get_auth_headers(client)
    # First create one
    biz_id = "33333333333333333333333333333333"
    clean_reviews(biz_id, DEMO_USER["id"])
    payload = {
        "business_id": biz_id,
        "rating": 1.0,
        "comment": "Para borrar",
        "images": []
    }
    res = client.post("/api/v1/reviews/", json=payload, headers=headers)
    review_id = res.json()["id"]
    
    # Then delete it
    response = client.delete(f"/api/v1/reviews/{review_id}", headers=headers)
    assert response.status_code == 204
    
    # Verify it's gone (not returned by get_review)
    response = client.get(f"/api/v1/reviews/{review_id}")
    assert response.status_code == 404

def test_get_reviews(client):
    response = client.get("/api/v1/reviews/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_review(client):
    headers = get_auth_headers(client)
    # First create one
    biz_id = "33333333333333333333333333333333"
    clean_reviews(biz_id, DEMO_USER["id"])
    payload = {
        "business_id": biz_id,
        "rating": 4.0,
        "comment": "Buena experiencia",
        "images": []
    }
    res = client.post("/api/v1/reviews/", json=payload, headers=headers)
    review_id = res.json()["id"]
    
    # Get it
    response = client.get(f"/api/v1/reviews/{review_id}")
    assert response.status_code == 200
    assert response.json()["id"] == review_id
    assert response.json()["comment"] == "Buena experiencia"

def test_update_review(client):
    headers = get_auth_headers(client)
    # First create one
    biz_id = "33333333333333333333333333333333"
    clean_reviews(biz_id, DEMO_USER["id"])
    payload = {
        "business_id": biz_id,
        "rating": 3.0,
        "comment": "Comentario original",
        "images": []
    }
    res = client.post("/api/v1/reviews/", json=payload, headers=headers)
    review_id = res.json()["id"]
    
    # Update it
    update_payload = {
        "rating": 4.0,
        "comment": "Comentario actualizado"
    }
    response = client.put(f"/api/v1/reviews/{review_id}", json=update_payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["rating"] == 4.0
    assert response.json()["comment"] == "Comentario actualizado"

def test_get_review_not_found(client):
    response = client.get("/api/v1/reviews/99999999999999999999999999999999")
    assert response.status_code == 404

def test_update_review_not_found(client):
    headers = get_auth_headers(client)
    response = client.put("/api/v1/reviews/99999999999999999999999999999999", json={"comment": "Test"}, headers=headers)
    assert response.status_code == 404

def test_delete_review_not_found(client):
    headers = get_auth_headers(client)
    response = client.delete("/api/v1/reviews/99999999999999999999999999999999", headers=headers)
    assert response.status_code == 404
