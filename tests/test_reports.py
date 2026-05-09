def test_create_report(client):
    response = client.post("/api/v1/reports/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]

def test_get_reports(client):
    response = client.get("/api/v1/reports/")
    assert response.status_code == 200
    assert "por implementar" in response.json()["message"]
