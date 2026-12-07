# Development setup

This repository contains the existing Starter preview and a separate Stage 1 SaaS foundation. The preview remains a demonstration; it is not the backend or authentication system.

See [docs/development-environment.md](docs/development-environment.md) for detected tool versions and platform setup notes.

## Backend

Use Python 3.12 or 3.13. In PowerShell:

```powershell
Set-Location backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item ..\.env.example .env
python -m uvicorn app.main:app --reload
```

If the Windows Store app-execution alias shadows the Python installation, invoke the installed `python.exe` directly to create the virtual environment.

The API is available at `http://127.0.0.1:8000`; its interactive API documentation is at `/docs`. The `/health` and `/ready` endpoints report process health/readiness only. The optional `DATABASE_URL` is configuration for future development; this stage does not connect to PostgreSQL.

Run backend checks from `backend/`:

```powershell
python -m ruff format --check app tests
python -m ruff check app tests
python -m mypy app
python -m pytest
```

## Flutter web client

Install the Flutter SDK version documented in [docs/development-environment.md](docs/development-environment.md), then run:

```powershell
Set-Location flutter_app
flutter pub get
flutter run -d chrome
```

The client uses compile-time configuration values, for example:

```powershell
flutter run -d chrome --dart-define=API_BASE_URL=http://127.0.0.1:8000 --dart-define=APP_ENV=development
```

Run `dart format lib test`, `flutter analyze`, `flutter test`, and `flutter build web` from `flutter_app/`. No deployment is configured.

## PostgreSQL

PostgreSQL is not connected in Stage 1. For future local development, use a native PostgreSQL installation and a local development database; set `DATABASE_URL` in the ignored `.env` file. Do not use production credentials or real school data. No schema or migrations are included.

## Scope and preservation

The SaaS foundation is independent of the existing demo. Do not use the demo or uploaded ZIP as a source for application code. Preserve `website-assets/`, the demo files, and the ZIP unchanged.
