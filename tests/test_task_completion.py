from datetime import datetime


def _create_task(client, title="Complete Veyra job"):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 201
    return response.get_json()


def test_complete_task_succeeds(client):
    created = _create_task(client)

    response = client.patch(f"/tasks/{created['id']}/complete")

    assert response.status_code == 200
    updated = response.get_json()
    assert updated["id"] == created["id"]
    assert updated["completed"] is True
    assert updated["completed_at"]
    # Must be a valid UTC ISO 8601 timestamp with a timezone offset.
    parsed = datetime.fromisoformat(updated["completed_at"])
    assert parsed.utcoffset() is not None
    assert parsed.utcoffset().total_seconds() == 0


def test_complete_task_is_idempotent(client):
    created = _create_task(client)

    first = client.patch(f"/tasks/{created['id']}/complete")
    assert first.status_code == 200
    first_body = first.get_json()
    assert first_body["completed"] is True
    first_completed_at = first_body["completed_at"]

    second = client.patch(f"/tasks/{created['id']}/complete")
    assert second.status_code == 200
    second_body = second.get_json()
    assert second_body["completed"] is True
    assert second_body["completed_at"] == first_completed_at


def test_complete_unknown_task_returns_404(client):
    response = client.patch("/tasks/999/complete")

    assert response.status_code == 404
    assert response.get_json() == {"error": "task not found"}
