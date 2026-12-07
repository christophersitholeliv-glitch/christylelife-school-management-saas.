# ChristyleLife School Management development rules

## Product and architecture

- Build a commercial, multi-tenant school management SaaS for independent schools across Africa. Christylelife Academy is a potential customer, not the platform boundary.
- Use Flutter for the client, FastAPI for the API, and PostgreSQL as the planned central database.
- Keep the codebase a modular monolith. Do not copy code, schemas, or architecture from the existing demo, uploaded ZIP, or the unrelated NGOMUSA project.
- Keep the root demo and its reference assets separate from the SaaS implementation.

## Security and privacy

- Never commit real credentials, tokens, private keys, student records, or school data. Use placeholders in examples and keep local `.env` files ignored.
- Treat school and learner data as sensitive. Do not emit secrets or personal data in logs, errors, tests, or fixtures.
- Keep authorization, tenant isolation, and access-control decisions explicit when those later stages are approved; do not imply that Stage 1 implements them.
- Do not add migrations, business tables, production infrastructure, or tenant RLS in Stage 1.

## Approval gates and scope

- Implement only the currently approved stage and its accepted file manifest.
- Stage 1 is foundation only. Do not add authentication, onboarding, school workflows, finance, attendance, examinations, notifications, subscriptions, offline sync, or deployment.
- Do not begin Stage 2, change DNS or official email, or merge into `main` without explicit approval.
- Never disable branch protection or modify `main` as a workaround.
- Preserve `website-assets/` completely: do not read its contents, edit, move, rename, delete, stage, or commit anything inside it.
- Preserve the existing demo files and uploaded ZIP. Do not access or modify the separate Cloudflare-hosted application.

## Development workflow

Follow `BUILD → TEST → FIX → DOCUMENT → TICK DONE → REPORT → REQUEST APPROVAL → NEXT STAGE`.

- Run the smallest relevant checks first, then the Stage 1 acceptance checks.
- Do not mark checklist items complete until implementation and required tests pass.
- Report unavailable tools and blocked checks accurately. Do not install software without separate approval.
- Keep changes focused, use existing project conventions, and document setup and verification commands.
