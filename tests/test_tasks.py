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


def test_count_tasks_returns_zero_when_empty(client):
    response = client.get("/tasks/count")

    assert response.status_code == 200
    assert response.get_json() == {"count": 0}


def test_count_tasks_reflects_created_tasks(client):
    client.post("/tasks", json={"title": "First task"})
    client.post("/tasks", json={"title": "Second task"})

    response = client.get("/tasks/count")

    assert response.status_code == 200
    assert response.get_json() == {"count": 2}


def test_count_tasks_updates_after_deletion_scenario(client):
    """Count must be derived from live data, not hardcoded."""
    client.post("/tasks", json={"title": "Only task"})

    first = client.get("/tasks/count")
    assert first.status_code == 200
    assert first.get_json() == {"count": 1}

    client.post("/tasks", json={"title": "Another task"})

    second = client.get("/tasks/count")
    assert second.status_code == 200
    assert second.get_json() == {"count": 2}
