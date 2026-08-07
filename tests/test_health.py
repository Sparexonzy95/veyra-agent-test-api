def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_service_info_endpoint_exists(client):
    response = client.get("/api/service-info")

    assert response.status_code == 200


def test_service_info_returns_valid_json(client):
    response = client.get("/api/service-info")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() is not None


def test_service_info_service_name(client):
    response = client.get("/api/service-info")

    assert response.status_code == 200
    assert response.get_json()["service"] == "veyra-agent-test-api"


def test_service_info_status(client):
    response = client.get("/api/service-info")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_service_info_exact_response(client):
    response = client.get("/api/service-info")

    assert response.status_code == 200
    assert response.get_json() == {"service": "veyra-agent-test-api", "status": "ok"}
