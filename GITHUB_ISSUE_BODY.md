# Implement task completion endpoint

## Summary

Add an endpoint that marks an existing task as completed.

## Required endpoint

```http
PATCH /tasks/<task_id>/complete
```

The endpoint does not require a request body.

## Acceptance criteria

1. When the task exists and is incomplete, return HTTP `200`.
2. Set `completed` to `true`.
3. Set `completed_at` to a non-empty UTC ISO 8601 timestamp.
4. Return the updated task as JSON.
5. Calling the endpoint again for the same completed task must be idempotent:
   - return HTTP `200`;
   - keep `completed` as `true`;
   - do not change the original `completed_at` value.
6. When the task does not exist, return HTTP `404` with:

```json
{
  "error": "task not found"
}
```

7. Add automated Pytest coverage for:
   - successful completion;
   - idempotent repeated completion;
   - unknown task;
   - existing tests continuing to pass.
8. Do not add a database or external service.
9. Do not change the response format of any existing endpoint.
10. Open a pull request against the `main` branch.

## Required stack

- Python 3.11+
- Flask 3
- Pytest

## Files likely involved

- `app.py`
- `tests/test_task_completion.py`

## Definition of done

The task is complete when:

```bash
pytest
```

passes and the pull request satisfies every acceptance criterion above.
