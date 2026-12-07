"""Tests for the public error response format."""

from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_http_errors_use_standard_envelope(client: TestClient) -> None:
    response = client.get("/not-found")

    assert response.status_code == 404
    assert response.json() == {
        "error": {
            "code": "http_error",
            "message": "The request could not be completed.",
        }
    }


def test_http_exception_details_are_not_exposed() -> None:
    app = create_app(Settings(environment="test", log_level="CRITICAL", _env_file=None))

    @app.get("/__test__/http-error")
    async def http_error_fixture() -> None:
        raise HTTPException(status_code=418, detail="token=example-secret")

    with TestClient(app) as client:
        response = client.get("/__test__/http-error")

    assert response.status_code == 418
    assert response.json() == {
        "error": {
            "code": "http_error",
            "message": "The request could not be completed.",
        }
    }
    assert "example-secret" not in response.text


def test_validation_errors_do_not_echo_submitted_input() -> None:
    app = create_app(Settings(environment="test", log_level="CRITICAL", _env_file=None))

    @app.get("/__test__/validation")
    async def validation_fixture(secret_value: int) -> dict[str, int]:
        return {"value": secret_value}

    with TestClient(app) as client:
        response = client.get("/__test__/validation", params={"secret_value": "not-an-integer"})

    assert response.status_code == 422
    assert response.json() == {
        "error": {
            "code": "validation_error",
            "message": "Request validation failed.",
        }
    }
    assert "not-an-integer" not in response.text
