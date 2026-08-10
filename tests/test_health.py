def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_ping(client):
    response = client.get("/api/ping")

    assert response.status_code == 200
    assert response.get_json() == {"message": "pong"}
