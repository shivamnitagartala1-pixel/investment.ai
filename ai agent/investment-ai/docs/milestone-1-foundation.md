# Milestone 1 Foundation

This milestone establishes the deployable project shell.

## Included

- Backend project structure
- Frontend project structure
- FastAPI application factory
- Environment-based settings
- CORS
- Logging
- Request ID middleware
- Central error handlers
- SQLAlchemy async engine
- Alembic migration environment
- PostgreSQL Docker service
- ChromaDB Docker service
- React, TypeScript, Vite, Tailwind shell
- Health endpoints
- Pytest smoke test
- CI workflow

## Intentionally Excluded

- AI agents
- LangGraph research workflows
- RAG ingestion
- Authentication
- Company, financial, news, valuation, or report business logic

## Health Endpoints

- `/api/v1/health/live`: confirms the FastAPI app is running.
- `/api/v1/health/ready`: confirms the FastAPI app can reach PostgreSQL.

## Why This Foundation

The backend and frontend are separated so each can scale and deploy independently.
PostgreSQL is wired early because every future milestone will rely on durable state.
ChromaDB, LangGraph, and the OpenAI SDK are installed now so later milestones can add AI workflows without changing the base runtime.
Docker Compose gives the team a repeatable development environment from the first milestone.
