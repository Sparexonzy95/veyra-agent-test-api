def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_build_info(client):
    response = client.get("/api/build-info")

    assert response.status_code == 200
    assert response.is_json
    body = response.get_json()
    assert "service" in body
    assert "version" in body
    assert "status" in body
    assert body["status"] == "ok"
