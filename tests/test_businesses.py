def test_get_businesses(client):
    response = client.get("/api/v1/businesses/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_get_nearby_businesses(client):
    response = client.get("/api/v1/businesses/nearby")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_get_business(client):
    response = client.get("/api/v1/businesses/123")
    assert response.status_code == 200
    assert "123" in response.json()["message"]

def test_create_business(client):
    response = client.post("/api/v1/businesses/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]
