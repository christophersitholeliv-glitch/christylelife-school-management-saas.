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
- [x] GitHub Actions development checks pass (run 47812182824, attempt 2).
- [x] Example configuration contains placeholders only.
- [x] Developer setup instructions match the implemented commands.
- [x] PostgreSQL remains development/testing configuration only; no migrations, business tables, or RLS were added.
- [x] Existing demo files, ZIP, and assets remain unchanged; README was updated only to clarify the preview/foundation separation and add Stage 1 documentation links.
- [x] No deployment or Stage 2 work was introduced.

GitHub Actions run [47812182824](https://github.com/christophersitholeliv-glitch/christylelife-school-management-saas./actions/runs/47812182824) completed successfully on `stage-1-foundation`. Both Backend checks and Flutter checks passed.

### CI and test warnings

- GitHub Actions emitted two Node.js 20 deprecation warnings: the Flutter job identified `actions/checkout@v4`; the Backend job identified `actions/checkout@v4` and `actions/setup-python@v5`. These actions were being forced to run on Node.js 24.
- The local backend test run emitted a Starlette/httpx deprecation warning: using `httpx` with `starlette.testclient` is deprecated; the warning recommends `httpx2`.
- The Backend CI log included a Node.js `[DEP0169]` `url.parse()` deprecation warning during cache upload. Its upstream source has not been established.

Checklist items are completed only after the relevant command or acceptance check passes. Stage 1 is not complete until every applicable item is verified.
