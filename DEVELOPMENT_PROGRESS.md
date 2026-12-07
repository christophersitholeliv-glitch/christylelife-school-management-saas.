# Development progress

## Project stages

- [ ] Stage 1 — Foundation: Flutter client shell, FastAPI API foundation, development checks, and project documentation.
- [ ] Stage 2 — To be defined and explicitly approved.
- [ ] Later stages — To be defined and explicitly approved.

## Stage 1 acceptance checklist

- [x] FastAPI starts locally.
- [x] `/health`, `/ready`, and the `/api/v1` route respond as documented.
- [x] Backend formatting, linting, type analysis, and tests pass.
- [x] Flutter web build, formatting, analysis, and tests pass.
- [ ] GitHub Actions development checks pass.
- [x] Example configuration contains placeholders only.
- [x] Developer setup instructions match the implemented commands.
- [x] PostgreSQL remains development/testing configuration only; no migrations, business tables, or RLS were added.
- [x] Existing demo files, ZIP, and assets remain unchanged; README was updated only to clarify the preview/foundation separation and add Stage 1 documentation links.
- [x] No deployment or Stage 2 work was introduced.

GitHub Actions has been configured but has not run from this local worktree; the CI acceptance item remains incomplete pending a remote run.

Checklist items are completed only after the relevant command or acceptance check passes. Stage 1 is not complete until every applicable item is verified.
