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

This phase intentionally includes only Login, Dashboard, and Students list. No backend, real account security, database, or real student records are connected. The uploaded ZIP is preserved in the repository; unpack it locally to inspect its original assets before deciding what to reuse.
