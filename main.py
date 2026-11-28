import os
import secrets
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

from database import init_db
from routers import auth, data_transfer, notes, projects, tasks, views

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)


def _load_session_secret() -> str:
    """Resolve the session secret from env or .env, falling back to an ephemeral key."""
    env_secret = os.environ.get("SESSION_SECRET")
    if env_secret:
        return env_secret

    env_path = os.path.join(BASE_DIR, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as env_file:
            for line in env_file:
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and "=" in stripped:
                    key, val = stripped.split("=", 1)
                    if key.strip() == "SESSION_SECRET":
                        cleaned = val.strip().strip('"').strip("'")
                        if cleaned:
                            return cleaned

    return secrets.token_urlsafe(32)


SESSION_KEY = _load_session_secret()

app = FastAPI()

app.add_middleware(SessionMiddleware, secret_key=SESSION_KEY)
app.mount("/static", StaticFiles(directory="static"), name="static")

init_db()

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(tasks.router)
app.include_router(views.router)
app.include_router(notes.router)
app.include_router(data_transfer.router)

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("static/favicon.ico")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
