# Development environment

## Verified on the implementation workstation

These versions/availability results were checked on 2026-12-07:

| Tool | Result |
|---|---|
| Git | 2.56.0.windows.3 |
| Flutter | 3.47.8 stable |
| Dart | 3.13.7 stable |
| Python | 3.12.10 installed per-user after separate approval. The `python` command still resolves to the Windows Store app-execution alias, and the `py` launcher was not found; use the installed executable or a project virtual environment. |
| PostgreSQL | `psql` command not found; installed server version is unverified. |
| Docker | `docker` command not found. |

The initial availability check did not install or update software. Python 3.12.10 and the project dependencies were installed later only after separate approval. No PostgreSQL or Docker software was installed. Do not infer that a PostgreSQL server is absent solely because its command-line client was unavailable.

## Project toolchain targets

- Python 3.12 or 3.13 for the backend; CI uses Python 3.12.
- Flutter 3.47.8 stable and its bundled Dart 3.13.7 for the web client and CI.
- Git for source control.
- PostgreSQL is planned for later development/testing configuration; Stage 1 does not connect to it or create schema.
- Docker is optional and is not required by this project.

## Local setup guidance

Use Python 3.12 or 3.13 and the Flutter 3.47.8 stable SDK. On Windows, if the Store app-execution alias shadows Python, invoke the installed `python.exe` directly when creating the virtual environment. No installation is performed by this project setup guide.

For PostgreSQL development when needed later, use a native PostgreSQL installation on the development machine, create a local-only development database, and store its placeholder-replaced connection string in the ignored `.env` file. Never use production credentials or real school/learner data in development.

The checked workstation did not have a usable Python interpreter, `psql`, or Docker command available. Backend checks therefore require Python to be installed separately; PostgreSQL and Docker are not needed to run the Stage 1 backend tests.
