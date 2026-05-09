def test_create_review(client):
    response = client.post("/api/v1/reviews/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_delete_review(client):
    response = client.delete("/api/v1/reviews/123")
    assert response.status_code == 200
    assert "123" in response.json()["message"]
