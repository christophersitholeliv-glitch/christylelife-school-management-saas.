"""Structured logging with redaction for common secret values."""

import json
import logging
import re
from collections.abc import Mapping
from datetime import UTC, datetime
from typing import Any

_SENSITIVE_KEY = re.compile(
    r"(?:password|passwd|secret|token|authorization|cookie|api[_-]?key|database[_-]?url|dsn)",
    re.IGNORECASE,
)
_KEY_VALUE_SECRET = re.compile(
    r"(?i)\b(password|passwd|secret|token|authorization|cookie|api[_-]?key|database[_-]?url)"
    r"(\s*[:=]\s*)(?:Bearer\s+)?([^\s,;]+)"
)
_BEARER_TOKEN = re.compile(r"(?i)\b(Bearer\s+)[A-Za-z0-9._~+/=-]+")
_DATABASE_CREDENTIAL = re.compile(r"(?i)(postgres(?:ql)?(?:\+\w+)?://[^:/@\s]+:)[^@\s]+(@)")


def redact_sensitive_data(value: Any, key: str | None = None) -> Any:
    """Redact sensitive mapping values and credentials embedded in strings."""
    if key is not None and _SENSITIVE_KEY.search(key):
        return "[REDACTED]"
    if isinstance(value, Mapping):
        return {
            str(item_key): redact_sensitive_data(item, str(item_key))
            for item_key, item in value.items()
        }
    if isinstance(value, (list, tuple)):
        return [redact_sensitive_data(item) for item in value]
    if isinstance(value, str):
        result = _KEY_VALUE_SECRET.sub(r"\1\2[REDACTED]", value)
        result = _BEARER_TOKEN.sub(r"\1[REDACTED]", result)
        return _DATABASE_CREDENTIAL.sub(r"\1[REDACTED]\2", result)
    return value


class RedactingFilter(logging.Filter):
    """Redact message text and structured fields before a record is formatted."""

    def filter(self, record: logging.LogRecord) -> bool:
        message = redact_sensitive_data(record.getMessage())
        record.msg = message
        record.args = ()

        standard_fields = set(logging.makeLogRecord({}).__dict__)
        for field in tuple(record.__dict__):
            if field not in standard_fields:
                record.__dict__[field] = redact_sensitive_data(
                    record.__dict__[field],
                    field,
                )
        return True


class JsonFormatter(logging.Formatter):
    """Format log records as one JSON object per line."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        standard_fields = set(logging.makeLogRecord({}).__dict__)
        for field, value in record.__dict__.items():
            if field not in standard_fields:
                payload[field] = value
        return json.dumps(payload, default=str, ensure_ascii=True)


def configure_logging(log_level: str) -> None:
    """Install a redacting JSON handler on the root logger."""
    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.addFilter(RedactingFilter())
    handler.setFormatter(JsonFormatter())
    root_logger.addHandler(handler)
    root_logger.setLevel(log_level.upper())
