# PeopleCore — HRMS Workforce Management Demo

A runnable assessment demo for employee lifecycle, attendance, leave, payroll preparation, payslips, performance, documents and audit trails.

## Demo status and boundaries
This is a synthetic-data technical assessment implementation, **not a production HR/payroll system**. Authentication is a demo role switcher; API storage is in-memory and resets when the API restarts. PostgreSQL schema and Docker services are included as architecture artifacts, but the demo API does not persist to PostgreSQL. Payroll/bank export, email/calendar and document integrations are simulated. No real money movement or external messages occur.

## Stack
- Frontend: Next.js App Router, React, TypeScript, Tailwind CSS
- Core API: Node.js, Express, Zod validation, JWT demo token, RBAC middleware
- Processing: Python, FastAPI, Pydantic, Decimal payroll calculations, analytics
- Data/infra: PostgreSQL schema, Redis service, Docker Compose
- Tests: Node built-in test runner, pytest, GitHub Actions
- API docs: OpenAPI via FastAPI and Postman collection

## Quick start (Docker)
Prerequisites: Docker Desktop / Docker Engine + Compose.

```bash
cp .env.example .env
docker compose up --build
```
Open:
- Frontend: http://localhost:3000
- Core API health: http://localhost:4000/api/v1/health
- Python service docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432 (peoplecore / demo_password)
- Redis: localhost:6379

Stop: `docker compose down`. Reset containers: `docker compose down -v`.

## Run without Docker
Prerequisites: Node.js 20+, Python 3.11+.

Terminal 1:
```bash
cd services/api
npm install
npm run dev
```
Terminal 2:
```bash
cd services/processing
python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Terminal 3:
```bash
cd apps/web
npm install
npm run dev
```
Open http://localhost:3000. The UI uses the demo API and includes seeded sample data.

## Demo walkthrough (screen recording, 5–7 minutes)
1. Open Dashboard and explain headcount, attendance, leave and payroll summary.
2. Employees → add an employee; search/filter and open a profile.
3. Onboarding → move a checklist item to complete; show progress.
4. Attendance → mark a person present/late and review the table.
5. Shifts → create or edit a shift.
6. Leave → submit a request, then switch role to Manager/HR and approve or reject it.
7. Payroll → configure components, run payroll, then open/download a sample payslip.
8. Performance → add a review and change its status.
9. Documents → upload a demo document record and download its sample text.
10. Audit & Integrations → show recorded actions and simulated export status.
11. Switch roles to demonstrate RBAC. Use Admin for unrestricted demo access.

## Demo accounts / roles
No password is required in this local assessment demo. Use the role selector in the top bar:
- Employee (self-service view)
- Manager (team approvals)
- HR Officer (people operations)
- Payroll Specialist (salary and payroll)
- Administrator (all modules)

The API accepts `Authorization: Bearer demo-token:<role>` for local demonstration. Replace this with a proper identity provider, refresh-token rotation and revocation before production.

## Tests
```bash
cd services/api && npm test
cd services/processing && pip install -r requirements.txt && pytest -q
```
The frontend includes a TypeScript/Next build check via `npm run build` (requires dependency installation).

## Architecture
- `apps/web`: presentation only; calls versioned Express REST endpoints.
- `services/api`: authoritative business API and in-memory demo repository.
- `services/processing`: isolated payroll arithmetic and analytics service.
- PostgreSQL is the intended system of record; `database/schema.sql` documents relational ownership and constraints.
- Redis is included for future caching/job queue use; no background worker is claimed as production-ready.

## Security and engineering notes
- Server-side Zod/Pydantic validation and role checks are included.
- Salary routes are limited to payroll/admin roles; employee routes return only safe profile fields.
- API responses use `{ data }` / `{ error: { code, message } }`, request IDs, pagination and health checks.
- Payroll uses `Decimal` and explicit 2-decimal half-up rounding.
- Leave approval is guarded against non-pending requests; duplicate request IDs are rejected in the demo repository.
- Audit events are emitted for key mutations.
- `.env.example` contains placeholders only. Never commit `.env`.
- For production: persist data in PostgreSQL transactions, hash passwords, implement refresh/revocation, CSRF/CORS/rate limiting, encrypted object storage, real observability, backups, queue retries/idempotency and security review.

## Assessment coverage
See `docs/ASSESSMENT-MAP.md` for the 15-assessment mapping and implementation boundaries.
