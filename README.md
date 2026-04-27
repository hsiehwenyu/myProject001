# myProject001

A full-stack web application built with Vue 3 (frontend) and FastAPI (backend).

## Tech Stack

- **Frontend**: Vue 3 + TypeScript + Vite
- **Backend**: Python + FastAPI

## Project Structure

```
myProject001/
├── frontend/          # Vue 3 + TypeScript
│   └── src/
│       ├── assets/
│       ├── components/
│       ├── views/
│       ├── router/
│       └── stores/
└── backend/           # Python + FastAPI
    ├── main.py
    ├── requirements.txt
    └── app/
        ├── core/
        ├── api/v1/
        ├── models/
        └── schemas/
```

## Getting Started

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

- App: http://localhost:5173
