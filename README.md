# Practice Desk V2

A multi-tenant document-intelligence workspace for accounting practices.

## Current implementation status

- Batch 1 foundation: initial implementation scaffolded.
- Authentication: registration, login, current-user endpoint, Argon2 password hashing and JWT.
- Tenancy: firms, firm memberships, client workspaces and client memberships.
- Authorization: firm and client membership checks are server-side; client creation and member assignment are restricted to firm owners/admins.
- Automated tests: authentication and basic cross-firm isolation tests included.
- Not yet implemented: document upload, processing worker, extraction, retrieval, frontend and deployment.

Nothing is marked production-ready until the corresponding tests have been executed against PostgreSQL and the deployed environment.

## Prerequisites

- Python 3.11 or newer
- Docker Desktop with Docker Compose
- Git

## Windows PowerShell setup

From the repository root:

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Set a fresh local secret in `backend/.env` (do not commit it). Then start PostgreSQL from the repository root:

```powershell
cd ..
docker compose up -d db
```

Wait until PostgreSQL is healthy, then return to the backend:

```powershell
cd backend
alembic upgrade head
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs
Health: http://127.0.0.1:8000/health

## Tests

```powershell
cd backend
pytest -q
```

The included fast tests use SQLite with foreign-key enforcement for portability. A PostgreSQL migration and integration pass is still required before considering Batch 1 verified.

## V2 integrated run

1. `docker compose up -d db`
2. `cd backend && Copy-Item .env.example .env` (set a real SECRET_KEY)
3. `alembic upgrade head`
4. `pytest -q`
5. API: `uvicorn app.main:app --reload`
6. Worker in another terminal: `python -m app.workers.run`
7. Frontend: `cd frontend && npm install && npm run dev`

Windows note: this build maps PostgreSQL to host port **5433** because the verified development machine already had 5432 allocated. Tesseract must be installed and available on PATH for OCR; digital PDFs still use PyMuPDF without it.

## Batch 7 fixture smoke check

After installing backend requirements, run the deterministic fixture checks against the extracted UBI fixture directory:

```powershell
$env:PYTHONPATH="backend"
python evaluation/run_fixture_smoke.py "C:\path\to\UBI_SDE_Dense_Demo_Fixtures"
```

This verifies all 173 Meridian tax lines are preserved and the Cedar Schedule C specific deadline outranks the generic opening-page deadline. OCR-dependent fixture checks must be run with Tesseract installed.
