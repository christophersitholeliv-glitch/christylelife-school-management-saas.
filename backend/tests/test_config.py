"""Tests for environment-backed configuration."""

from app.core.config import Settings


def test_settings_read_environment_variables(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "Test API")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:example@localhost:5432/test")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Test API"
    assert settings.log_level == "DEBUG"
    assert settings.database_url is not None
    assert (
        settings.database_url.get_secret_value() == "postgresql://user:example@localhost:5432/test"
    )
