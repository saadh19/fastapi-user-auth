import pytest
from fastapi.testclient import TestClient
from main import app
import mongomock

# Mock DB
@pytest.fixture
def mock_db(monkeypatch):
    mock_client = mongomock.MongoClient()
    mock_db = mock_client["auth"]
    mock_collection = mock_db["users"]

    # Override real DB
    monkeypatch.setattr(
        "database.connection.users_collection",
        mock_collection
    )

    return mock_collection


@pytest.fixture
def client(mock_db):
    return TestClient(app)