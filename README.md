# clyro-e2e-backend-db

A minimal Flask + PostgreSQL API (no frontend, no worker/cache) — used as the "backend + database"
test fixture for Clyro's Step 4 IaC-generation e2e tests. Deliberately a different framework than
the Django `test-app` fixture, to exercise framework detection more broadly.

- `GET /health` — health check
- `GET /notes`, `POST /notes` — a trivial CRUD resource backed by Postgres via SQLAlchemy

Reads `DATABASE_URL` from the environment.
