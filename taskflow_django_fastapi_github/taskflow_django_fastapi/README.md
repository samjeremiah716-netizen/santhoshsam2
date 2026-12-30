# TaskFlow — Django + FastAPI

A GitHub-ready starter project showing two Python frameworks working together.

- **Django + Django REST Framework** stores tasks, provides CRUD endpoints, and includes the admin panel.
- **FastAPI** calls the Django API and calculates task analytics.
- **SQLite** keeps setup simple; no separate database server is needed.

## Architecture

```text
Client --> Django (8000) --> SQLite
   |
   +----> FastAPI (8001) --> HTTP request to Django /api/tasks/
```

## Requirements

Python 3.10+ and Git.

## Run locally

1. Clone the repository and enter the folder:

   ```bash
   git clone https://github.com/YOUR-USERNAME/taskflow-django-fastapi.git
   cd taskflow-django-fastapi
   ```

2. Create and activate a virtual environment.

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install packages and create your local environment file:

   ```bash
   pip install -r requirements.txt
   ```

   Windows: `Copy-Item .env.example .env`  
   macOS/Linux: `cp .env.example .env`

4. Set up Django:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Start both services in separate terminals (activate `.venv` in both).

   Terminal 1 — Django:
   ```bash
   python manage.py runserver 8000
   ```

   Terminal 2 — FastAPI:
   ```bash
   uvicorn analytics_api.main:app --reload --port 8001
   ```

## URLs

| Purpose | URL |
|---|---|
| Django home | http://127.0.0.1:8000/ |
| Django admin | http://127.0.0.1:8000/admin/ |
| Task CRUD API | http://127.0.0.1:8000/api/tasks/ |
| FastAPI health | http://127.0.0.1:8001/health |
| Analytics summary | http://127.0.0.1:8001/analytics/summary |
| FastAPI interactive docs | http://127.0.0.1:8001/docs |

Create a task from the Django browsable API, Postman, or with curl:

```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ -H "Content-Type: application/json" -d '{"title":"My first task","description":"Try the APIs","completed":false}'
```

Then open the FastAPI analytics endpoint. It fetches the tasks from Django and reports totals, completed/pending counts, overdue tasks, and completion percentage.

## Tests

```bash
python manage.py test
```

## Push to GitHub

1. Create an empty GitHub repository named `taskflow-django-fastapi`.
2. From this folder, run:

   ```bash
   git init
   git add .
   git commit -m "Initial commit: Django and FastAPI TaskFlow project"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/taskflow-django-fastapi.git
   git push -u origin main
   ```

Replace `YOUR-USERNAME` with your GitHub username. `.env`, the local SQLite database, and virtual environments are excluded from Git.

## Security note

This is a learning/portfolio project. The task API is intentionally open for easy local testing; add authentication and stricter permissions before deploying it publicly. Never commit your real `.env` file or production secret key.
