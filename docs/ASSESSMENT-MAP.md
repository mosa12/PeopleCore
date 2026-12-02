# Mandatory assessment coverage and honest implementation status

| # | Assessment | Demo implementation / evidence | Boundary |
|---|---|---|---|
| 01 | HRMS frontend | Next.js responsive dashboard, navigation, employee CRUD, leave, attendance, payroll preview, reviews, documents | Browser state is demo state; no production-grade persistence |
| 02 | Backend APIs | Versioned Express routes for employees, departments, attendance, shifts, leave, payroll, payslips, performance, documents, audit | In-memory repository |
| 03 | HR database model | PostgreSQL DDL with FK, unique/check constraints and indexes | DDL provided; API demo does not persist to DB |
| 04 | HR data security | Demo role switcher, API RBAC, restricted salary routes, audit events | Demo bearer tokens are not real authentication |
| 05 | Python payroll engine | FastAPI + Pydantic + Decimal rounding, overtime, unpaid leave, PF, tax; pytest | Configurable request rules, not statutory payroll advice |
| 06 | Workforce analytics | FastAPI headcount, attendance and leave metrics | Aggregates supplied synthetic records |
| 07 | Attendance and leave | Duplicate attendance guard, overlap detection, pending-only approval; UI corrections | No real timezone/holiday calendar integration or DB transaction |
| 08 | Third-party integrations | Mock email/calendar, document, bank CSV export adapters in UI | Simulated only; no external calls |
| 09 | Docker HRMS stack | Compose includes web, API, processing, PostgreSQL, Redis | Redis is provisioned; no BullMQ worker implemented |
| 10 | Quality / tests | Node tests, pytest, CI workflow | Add full browser E2E tests before production |
| 11 | API documentation | FastAPI OpenAPI docs and Postman collection | Express route list documented in README |
| 12 | Deployment readiness | Dockerfiles, env example, health checks, CI | No cloud deployment or DNS/HTTPS configured |
| 13 | Observability | Request ID, health endpoints, console error log | Metrics/tracing dashboard not included |
| 14 | Reliability | Validation, duplicate/overlap checks, graceful API shutdown | Persistent retry queue and recovery console not included |
| 15 | Evidence / handover | Demo script, setup docs, tests and architecture notes | Record your own screen capture and attach it to submission |

**Do not claim production completion.** The brief excerpt supplied ends during Assessment 09. The remaining assessment titles were not visible; items 10–15 above are supporting engineering deliverables inferred from the stated learning outcomes, not invented official assessment titles.
