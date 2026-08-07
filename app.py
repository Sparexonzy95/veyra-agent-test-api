from __future__ import annotations

from datetime import datetime, timezone
from itertools import count
from typing import Any

from flask import Flask, jsonify, request

app = Flask(__name__)

_tasks: dict[int, dict[str, Any]] = {}
_id_sequence = count(1)


def reset_store() -> None:
    """Reset the in-memory store. Used by tests."""
    global _id_sequence
    _tasks.clear()
    _id_sequence = count(1)


@app.get("/health")
def health() -> tuple[Any, int]:
    return jsonify({"status": "ok"}), 200


@app.get("/api/service-info")
def service_info() -> tuple[Any, int]:
    return jsonify({"service": "veyra-agent-test-api", "status": "ok"}), 200


@app.get("/tasks")
def list_tasks() -> tuple[Any, int]:
    return jsonify({"tasks": list(_tasks.values())}), 200


@app.post("/tasks")
def create_task() -> tuple[Any, int]:
    payload = request.get_json(silent=True) or {}
    title = str(payload.get("title", "")).strip()

    if not title:
        return jsonify({"error": "title is required"}), 400

    task_id = next(_id_sequence)
    task = {
        "id": task_id,
        "title": title,
        "completed": False,
        "completed_at": None,
    }
    _tasks[task_id] = task
    return jsonify(task), 201


@app.get("/tasks/<int:task_id>")
def get_task(task_id: int) -> tuple[Any, int]:
    task = _tasks.get(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    return jsonify(task), 200


@app.patch("/tasks/<int:task_id>/complete")
def complete_task(task_id: int) -> tuple[Any, int]:
    task = _tasks.get(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404

    if not task["completed"]:
        task["completed"] = True
        task["completed_at"] = datetime.now(timezone.utc).isoformat()

    return jsonify(task), 200


@app.get("/tasks/stats")
def task_stats() -> tuple[Any, int]:
    total = len(_tasks)
    completed = sum(1 for task in _tasks.values() if task["completed"])
    pending = total - completed
    return jsonify({"total": total, "completed": completed, "pending": pending}), 200


if __name__ == "__main__":
    app.run(debug=True)
