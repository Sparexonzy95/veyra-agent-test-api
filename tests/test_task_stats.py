def test_stats_empty_store_returns_zeros(client):
    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert response.get_json() == {"total": 0, "completed": 0, "pending": 0}


def test_stats_contains_only_expected_keys(client):
    client.post("/tasks", json={"title": "Task one"})

    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert set(response.get_json().keys()) == {"total", "completed", "pending"}


def test_stats_counts_mixed_tasks(client):
    first = client.post("/tasks", json={"title": "Task one"})
    client.post("/tasks", json={"title": "Task two"})
    client.patch(f"/tasks/{first.get_json()['id']}/complete")

    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert response.get_json() == {"total": 2, "completed": 1, "pending": 1}


def test_stats_all_completed(client):
    first = client.post("/tasks", json={"title": "Task one"})
    second = client.post("/tasks", json={"title": "Task two"})
    client.patch(f"/tasks/{first.get_json()['id']}/complete")
    client.patch(f"/tasks/{second.get_json()['id']}/complete")

    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert response.get_json() == {"total": 2, "completed": 2, "pending": 0}
