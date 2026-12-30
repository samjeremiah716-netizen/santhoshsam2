import os
from datetime import date
import httpx
from fastapi import FastAPI, HTTPException

DJANGO_API_BASE_URL = os.getenv("DJANGO_API_BASE_URL", "http://127.0.0.1:8000")
app = FastAPI(title="TaskFlow Analytics API", description="Analytics service powered by Django task data.", version="1.0.0")

@app.get("/health", tags=["System"])
async def health():
    return {"status": "ok", "service": "TaskFlow Analytics API"}

@app.get("/analytics/summary", tags=["Analytics"])
async def task_summary():
    """Fetch tasks from Django and calculate a summary."""
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{DJANGO_API_BASE_URL.rstrip('/')}/api/tasks/")
            response.raise_for_status()
            payload = response.json()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=f"Could not retrieve tasks from Django: {exc.__class__.__name__}") from exc
    tasks = payload.get("results", []) if isinstance(payload, dict) else payload
    total = len(tasks)
    completed = sum(1 for task in tasks if task.get("completed"))
    pending = total - completed
    today = date.today().isoformat()
    overdue = [task for task in tasks if not task.get("completed") and task.get("due_date") and task["due_date"] < today]
    return {"total_tasks": total, "completed_tasks": completed, "pending_tasks": pending,
            "overdue_tasks": len(overdue), "completion_percentage": round(completed / total * 100, 2) if total else 0}
