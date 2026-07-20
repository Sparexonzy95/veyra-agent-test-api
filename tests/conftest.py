import pytest

from app import app, reset_store


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    reset_store()

    with app.test_client() as test_client:
        yield test_client
