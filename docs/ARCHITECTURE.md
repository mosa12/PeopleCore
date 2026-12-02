# Architecture and key decisions

```text
Browser (Next.js / TypeScript)
          |
          v
Express REST API (business rules, RBAC, validation, audit)
       /       \
      v         v
PostgreSQL    FastAPI processing
(system of    (payroll Decimal,
record target) analytics)
      |
    Redis (future cache / job queue)
```

Express owns employee, org, attendance, shift, leave, payroll run, payslip, review, document metadata and audit entities. FastAPI owns calculation and aggregation only; it receives validated payloads and does not become a second employee master. PostgreSQL is the intended durable system of record. Redis is reserved for caching and asynchronous work.

Payroll arithmetic uses Decimal to avoid binary floating point currency errors. Leave approval must be performed in a transaction in a production repository: lock the pending request and balance row, verify overlap/balance, update status and balance, insert audit event, then commit. Unique idempotency keys protect attendance ingestion. API demo uses an in-memory store, so those DB guarantees are documented in schema and API checks but not represented as durable transactional guarantees.

Role policy: employee self-service, manager approvals, HR people operations, payroll salary processing, administrator all. Salary data should be field-filtered in the server response, not hidden only in the UI.
