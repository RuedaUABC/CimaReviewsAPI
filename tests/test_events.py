def test_get_events(client):
    response = client.get("/api/v1/events/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_get_event(client):
    response = client.get("/api/v1/events/123")
    assert response.status_code == 200
    assert "123" in response.json()["message"]
