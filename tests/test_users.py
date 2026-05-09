def test_get_me(client):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_update_me(client):
    response = client.put("/api/v1/users/me")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_get_user(client):
    response = client.get("/api/v1/users/123")
    assert response.status_code == 200
    assert "123" in response.json()["message"]
