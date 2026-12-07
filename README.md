# ChristyleLife School

A small, responsive Starter-phase preview for a Zimbabwe school management SaaS: sign-in screen, school dashboard, and a searchable/filterable students list. The current screens use demonstration data only; the sign-in is a front-end mock and is not production authentication.

## Clone the repository and unpack the uploaded website

The GitHub repository name ends with a period, so the clone URL has two periods before `.git`:

```bash
git clone https://github.com/christophersitholeliv-glitch/christylelife-school-management-saas..git
cd 'christylelife-school-management-saas.'
unzip christylelife-website-upload.zip -d website-assets
```

On Windows PowerShell, replace the `unzip` command with:

```powershell
Expand-Archive -Path .\christylelife-website-upload.zip -DestinationPath .\website-assets
```

## Run the Starter preview

No build tools or dependencies are required. Open `index.html` in a browser, or serve this directory locally:

```bash
python -m http.server 8000
```

Then visit <http://localhost:8000>. Sign in with any valid email and a password of at least four characters to view the sample dashboard. Use the sidebar to switch between Dashboard and Students; search and grade filtering work on the sample student records.

## Current scope and next step

The existing Starter preview intentionally includes only Login, Dashboard, and Students list. Its sign-in is a front-end mock; it has no connected backend, real account security, database, or real student records. The uploaded ZIP is preserved in the repository; unpack it locally to inspect its original assets before deciding what to reuse.

## SaaS foundation (Stage 1)

This repository includes an independent Stage 1 SaaS foundation, separate from the Starter preview. It uses Flutter for the client, FastAPI for the API, and PostgreSQL as the planned central database for multiple independent schools. The initial Flutter target is web. No school workflows, authentication, database schema, or deployment are part of this foundation stage.

See [DEVELOPMENT.md](DEVELOPMENT.md) for setup and run instructions, [DEVELOPMENT_PROGRESS.md](DEVELOPMENT_PROGRESS.md) for acceptance status, and [TESTING_STRATEGY.md](TESTING_STRATEGY.md) for checks. Toolchain requirements and workstation availability are recorded in [docs/development-environment.md](docs/development-environment.md).
