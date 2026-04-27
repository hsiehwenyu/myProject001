# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Tech Stack

- **Frontend**: Vue 3 + TypeScript + Vite
- **Backend**: Python + FastAPI

## Project Structure

```
myProject001/
├── frontend/                  # Vue 3 (initialized after Node.js is installed)
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── views/
│   │   ├── router/
│   │   ├── stores/            # Pinia state management
│   │   └── main.ts
│   └── vite.config.ts
└── backend/
    ├── main.py                # FastAPI entry point
    ├── requirements.txt
    ├── .env                   # copy from .env.example
    └── app/
        ├── core/
        │   └── config.py      # settings via pydantic-settings
        ├── api/
        │   └── v1/
        │       ├── router.py  # aggregates all endpoint routers
        │       └── endpoints/ # one file per resource
        ├── models/            # DB models (e.g. SQLAlchemy)
        └── schemas/           # Pydantic request/response schemas
```

## Commands

### Frontend (Node.js required — install from https://nodejs.org/)

```bash
cd frontend
npm install           # first time
npm run dev           # dev server at http://localhost:5173
npm run build         # production build
npm run lint
```

Initialize (run once after installing Node.js):
```bash
npm create vite@latest frontend -- --template vue-ts
```

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env         # then edit as needed
uvicorn main:app --reload      # dev server at http://localhost:8000
```

- **API docs**: http://localhost:8000/docs (Swagger UI, auto-generated)
- **Run tests**: `pytest`
- **Run single test**: `pytest tests/test_file.py::test_name`

## API Design

All routes are versioned under `/api/v1/`. Add new resource endpoints by:

1. Creating `backend/app/api/v1/endpoints/<resource>.py` with an `APIRouter`
2. Defining Pydantic schemas in `backend/app/schemas/<resource>.py`
3. Registering the router in `backend/app/api/v1/router.py`

CORS is pre-configured to allow requests from `http://localhost:5173` (Vite dev server).

The `/health` endpoint at the root can be used for liveness checks.
