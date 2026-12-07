"""Shared fixtures for API tests."""

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


@pytest.fixture
def client() -> TestClient:
    """Create an isolated test client with test settings."""
    app = create_app(Settings(environment="test", log_level="CRITICAL", _env_file=None))
    with TestClient(app) as test_client:
        yield test_client
