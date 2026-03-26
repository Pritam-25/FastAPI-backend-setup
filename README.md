# Backend API (FastAPI Template)

FastAPI backend template with async database access, JWT auth, standardized API responses, and Alembic migrations.

## Tech Stack

- Python 3.13+
- FastAPI
- SQLModel + SQLAlchemy async engine
- PostgreSQL (via `psycopg`)
- Alembic migrations
- JWT authentication (`pyjwt`)
- Password hashing (`passlib` + `bcrypt`)
- Dependency and environment management with `uv`

## Project Structure

```text
.
|-- app/
|   |-- api/v1/routes/        # Route modules (auth, users)
|   |-- core/                 # Config, DB, security, exceptions
|   |-- models/               # SQLModel ORM models
|   |-- repository/           # Data-access layer
|   |-- schema/               # Pydantic request/response schemas
|   |-- services/             # Business logic
|   `-- main.py               # FastAPI app entrypoint
|-- alembic/
|   `-- versions/             # Migration versions
|-- alembic.ini
|-- pyproject.toml
|-- Dockerfile
`-- test_main.http
```

## Features Included

- API versioning under `/api/v1`
- Auth endpoints:
	- `POST /api/v1/auth/register`
	- `POST /api/v1/auth/login`
- Placeholder users endpoint:
	- `GET /api/v1/users/`
- Generic response envelope (`BaseResponse`)
- Global exception and validation error handling
- CORS configuration from environment variables

## Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DB_NAME
SECRET_KEY=replace-with-a-long-random-secret
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

Notes:

- `DATABASE_URL` should be a PostgreSQL URL.
- At runtime, the app converts `postgresql://` to `postgresql+psycopg://` for async DB usage.
- `CORS_ORIGINS` is a comma-separated list.

## Local Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Run DB migrations

```bash
uv run alembic upgrade head
```

### 3. Start the API (development)

```bash
fastapi dev
```

## API Docs

After starting the server:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Useful Commands

```bash
# Create a new migration after model changes
uv run alembic revision --autogenerate -m "describe change"

# Apply latest migrations
uv run alembic upgrade head

# Lint check
ruff check 

# Format
ruff format
```

## Docker

Build image:

```bash
docker build -t fastapi-backend-template .
```

Run container:

```bash
docker run --env-file .env -p 8000:80 fastapi-backend-template
```

## Example Requests

### Register

```http
POST /api/v1/auth/register
Content-Type: application/json

{
	"username": "demo_user",
	"email": "demo@example.com",
	"password": "StrongPassword123"
}
```

### Login

```http
POST /api/v1/auth/login
Content-Type: application/json

{
	"email": "demo@example.com",
	"password": "StrongPassword123"
}
```


