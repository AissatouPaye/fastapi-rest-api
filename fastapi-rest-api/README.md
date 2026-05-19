# FastAPI REST API

A clean, production-ready REST API built with **FastAPI**, **SQLAlchemy**, and **SQLite**.

## Features

- Full CRUD for Users and Items
- SQLAlchemy ORM with SQLite (easily swappable to PostgreSQL)
- Pydantic v2 data validation
- Auto-generated Swagger docs at `/docs`
- Docker + docker-compose support
- Pytest test suite

## Project Structure

```
fastapi-rest-api/
├── app/
│   ├── main.py          # Entry point, app setup
│   ├── config.py        # Settings from .env
│   ├── database.py      # SQLAlchemy engine & session
│   ├── models/          # SQLAlchemy ORM models
│   ├── schemas/         # Pydantic request/response schemas
│   ├── services/        # Business logic
│   └── routers/         # API endpoints
├── tests/               # Pytest test suite
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Getting Started

### 1. Clone and setup

```bash
git clone https://github.com/your-username/fastapi-rest-api.git
cd fastapi-rest-api

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env as needed
```

### 3. Run the API

```bash
uvicorn app.main:app --reload
```

API available at: `http://localhost:8000`  
Swagger docs: `http://localhost:8000/docs`

### 4. Run with Docker

```bash
docker compose up -d
```

### 5. Run tests

```bash
pytest tests/ -v
```

## API Endpoints

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/users/` | List all users |
| GET | `/api/v1/users/{id}` | Get user by ID |
| POST | `/api/v1/users/` | Create user |
| PUT | `/api/v1/users/{id}` | Update user |
| DELETE | `/api/v1/users/{id}` | Delete user |

### Items

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/items/` | List all items |
| GET | `/api/v1/items/{id}` | Get item by ID |
| GET | `/api/v1/items/owner/{owner_id}` | Items by owner |
| POST | `/api/v1/items/` | Create item |
| PUT | `/api/v1/items/{id}` | Update item |
| DELETE | `/api/v1/items/{id}` | Delete item |

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Pydantic v2](https://docs.pydantic.dev/)
- [Uvicorn](https://www.uvicorn.org/)
- [Pytest](https://pytest.org/)
