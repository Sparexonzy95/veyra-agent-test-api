def test_create_and_list_task(client):
    create_response = client.post("/tasks", json={"title": "Write verifier tests"})

    assert create_response.status_code == 201
    created = create_response.get_json()
    assert created == {
        "id": 1,
        "title": "Write verifier tests",
        "completed": False,
        "completed_at": None,
    }

    list_response = client.get("/tasks")

    assert list_response.status_code == 200
    assert list_response.get_json() == {"tasks": [created]}


def test_create_task_requires_title(client):
    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 400
    assert response.get_json() == {"error": "title is required"}


def test_get_unknown_task_returns_404(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "task not found"}
