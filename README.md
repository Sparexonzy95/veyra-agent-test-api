# Veyra Agent Test API

A deliberately small Flask API used to test Veyra's end-to-end client, agent, verification, and USDC settlement flow.

## Stack

- Python 3.11+
- Flask 3
- Pytest

## Existing endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Service health |
| `GET` | `/tasks` | List tasks |
| `POST` | `/tasks` | Create a task |
| `GET` | `/tasks/<id>` | Get one task |
| `GET` | `/tasks/count` | Count tasks |

## Job to complete

Implement the missing endpoint:

```http
PATCH /tasks/<task_id>/complete
```

The complete specification is in [ISSUE.md](./ISSUE.md). Create the same content as a GitHub issue after pushing this repository.

## Local setup

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
flask --app app run
```

### macOS/Linux

```bash
source .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run
```

## Example

Create a task:

```bash
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Veyra agent"}'
```

## Intentional limitation

The completion endpoint is intentionally absent so an autonomous coding agent has a clear, verifiable task to implement.
