# Investment AI Research Platform

Production-grade project foundation for an AI investment research platform.

Milestone 1 includes only the application foundation:

- FastAPI backend
- PostgreSQL connection plumbing
- SQLAlchemy 2.0 async engine
- Alembic migrations
- Pydantic v2 settings
- Logging
- CORS
- Request ID middleware
- Central error handling
- Health endpoints
- React, TypeScript, Vite, Tailwind frontend
- Docker and Docker Compose
- Pytest smoke test

No business logic, AI agents, authentication, research workflows, or report generation are implemented in this milestone.

## Project Layout

- `backend/`: FastAPI service, database setup, Alembic, tests
- `frontend/`: React, TypeScript, Vite, Tailwind application shell
- `docker/`: Dockerfiles and database initialization
- `docs/`: architecture and milestone notes
- `scripts/`: local development helper scripts
- `.github/`: CI workflow

## Quick Start With Docker

From the `investment-ai` directory:

1. Optional: create a local environment file from `.env.example`.
2. Start the stack:

   `docker compose up --build`

Services:

- Frontend: `http://localhost:5173`
- Backend API docs: `http://localhost:8000/docs`
- Live health: `http://localhost:8000/api/v1/health/live`
- Readiness health: `http://localhost:8000/api/v1/health/ready`
- PostgreSQL: `localhost:5432`
- ChromaDB: `http://localhost:8001`

The Compose defaults are for local development only. Use real secrets, pinned image tags, managed
databases, and separate deployment manifests for staging or production.

## Backend Local Development

From `backend/`:

1. Create `.env` from `.env.example`.

   PowerShell:

   `Copy-Item .env.example .env`

   macOS/Linux:

   `cp .env.example .env`
2. Install dependencies:

   `uv sync`

3. Run migrations:

   `uv run alembic upgrade head`

4. Start the API:

   `uv run uvicorn app.main:app --reload`

5. Run tests:

   `uv run pytest`

## Frontend Local Development

From `frontend/`:

1. Create `.env` from `.env.example`.

   PowerShell:

   `Copy-Item .env.example .env`

   macOS/Linux:

   `cp .env.example .env`
2. Install dependencies:

   `npm install`

3. Start Vite:

   `npm run dev`

4. Type-check:

   `npm run typecheck`

## Design Notes

- FastAPI is stateless so it can scale horizontally later.
- Long-running AI workflows are intentionally not implemented yet.
- PostgreSQL is the source of truth for transactional data.
- ChromaDB is included for future RAG milestones but unused in Milestone 1.
- The OpenAI SDK and LangGraph are installed but no agents are wired.
- Configuration is environment-driven so local, staging, and production deployments can share the same codebase.

## Environment Variables

Backend:

- `APP_NAME`: service display name.
- `APP_ENV`: runtime environment name.
- `APP_VERSION`: application version.
- `DEBUG`: enables FastAPI debug mode when set to `true`.
- `LOG_LEVEL`: one of `CRITICAL`, `ERROR`, `WARNING`, `INFO`, `DEBUG`, or `NOTSET`.
- `API_V1_PREFIX`: API prefix, default `/api/v1`.
- `BACKEND_CORS_ORIGINS`: comma-separated list or JSON array of allowed frontend origins.
- `CORS_ALLOW_CREDENTIALS`: whether browsers may send credentials across CORS requests.
- `DATABASE_URL`: SQLAlchemy PostgreSQL connection string.
- `SQL_ECHO`: enables SQL logging when set to `true`.
- `DATABASE_POOL_SIZE`: number of persistent database connections per backend process.
- `DATABASE_MAX_OVERFLOW`: extra temporary database connections allowed under load.
- `DATABASE_POOL_TIMEOUT`: seconds to wait for a database connection from the pool.
- `OPENAI_API_KEY`: reserved for later AI milestones.
- `CHROMA_HOST` and `CHROMA_PORT`: reserved for later RAG milestones.

Frontend:

- `VITE_API_BASE_URL`: optional absolute backend URL. Leave empty when using the Vite proxy.
- `VITE_PROXY_TARGET`: backend URL used by the local Vite dev proxy.
