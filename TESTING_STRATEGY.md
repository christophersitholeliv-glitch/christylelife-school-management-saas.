# Testing strategy

## Backend

From `backend/`, install the project and development extras in an approved Python environment, then run:

```powershell
python -m ruff format --check app tests
python -m ruff check app tests
python -m mypy app
python -m pytest
```

Tests cover process health/readiness, API version routing, standardized safe errors, environment settings, and structured-log redaction. Tests use an in-process FastAPI client and do not require PostgreSQL.

## Flutter

From `flutter_app/`, after dependencies have been resolved:

```powershell
dart format --output=none --set-exit-if-changed lib test
flutter analyze --no-pub
flutter test --no-pub
flutter build web --no-pub
```

Widget tests cover application startup and the initial shell. The build target is web for this foundation; no business workflows are tested.

## Continuous integration

GitHub Actions runs backend formatting, linting, type analysis, and tests, plus Flutter formatting, analysis, and tests. It does not deploy or provision a database.

## Database boundaries

Stage 1 has no database client, migrations, business tables, or tenant schema. PostgreSQL connectivity and persistence tests are intentionally deferred.
