"""Tests for structured log redaction."""

import json
import logging

from app.core.logging import JsonFormatter, RedactingFilter, redact_sensitive_data


def test_redacts_sensitive_mapping_fields_and_connection_credentials() -> None:
    value = redact_sensitive_data(
        {
            "authorization": "Bearer example-token",
            "database_url": "postgresql://dev_user:example-password@localhost:5432/school",
            "message": "token=example-token",
            "header": "authorization: Bearer header-secret",
        }
    )

    assert value == {
        "authorization": "[REDACTED]",
        "database_url": "[REDACTED]",
        "message": "token=[REDACTED]",
        "header": "authorization: [REDACTED]",
    }


def test_json_formatter_emits_structured_redacted_fields() -> None:
    record = logging.LogRecord("test", logging.INFO, __file__, 1, "request", (), None)
    record.password = "do-not-log"
    record.school_id = "school-123"
    RedactingFilter().filter(record)

    payload = json.loads(JsonFormatter().format(record))

    assert payload["password"] == "[REDACTED]"
    assert payload["school_id"] == "school-123"
    assert payload["message"] == "request"
