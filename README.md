# Fast Project Manager

Fast Project Manager is a lightweight personal productivity web application built to organize projects, tasks, deadlines, and technical notes. Inspired by minimalist tools such as Notion and Trello, it focuses on speed, clean workflows, and quick access to essential information.

## Screenshots

![Login](static/image/login_image.png)
![Dashboard](static/image/dashboard_image_com_tarefas.png)
![Projects](static/image/projetos.png)
![Calendar](static/image/calendario.png)

## Tech Stack

- **Backend:** Python with FastAPI and Uvicorn
- **Database:** SQLite (with foreign keys enabled)
- **Frontend:** HTML5 (Jinja2 Templates), modular CSS3, Vanilla JavaScript
- **Security:** `scrypt` password hashing (`hashlib.scrypt` + random per-user salt) and signed session cookies
- **Integrations & Backup:** `urllib.request` (GitHub Issues import) and `zipfile` + `json` (compressed data export)

## Project Goals

Built as a focused personal project and task organizer without unnecessary multi-team overhead. It provides:
- Project and task management with operational status tracking and deadlines
- Monthly deadline calendar and productivity summary reports
- Rich task-linked notes with `.txt` export
- Compressed JSON + `.zip` backup export and GitHub Issues import

## Getting Started

### 1. Prerequisites
- Python 3.10+ installed.

### 2. Virtual Environment Setup
```bash
python -m venv venv
venv\Scripts\activate.bat   # Windows
source venv/bin/activate    # Linux/macOS

pip install -r requirements.txt
```

### 3. Environment Variables (Optional in Development)
```bash
cp .env.example .env
```
Set `SESSION_SECRET` inside `.env` to persist session cookies across server restarts (use a long random secret in production).

### 4. Running the Server
Start the application directly:
```bash
python main.py
```
Or run with auto-reload during development:
```bash
uvicorn main:app --reload
```
The app will be available at `http://127.0.0.1:8000`.

## Project Structure

```text
Fast-Project-Manager/
├── routers/
│   ├── auth.py
│   ├── data_transfer.py
│   ├── notes.py
│   ├── projects.py
│   ├── tasks.py
│   └── views.py
├── static/
│   ├── css/
│   │   ├── about.css
│   │   ├── base.css
│   │   ├── calendar.css
│   │   ├── dashboard.css
│   │   ├── data_transfer.css
│   │   ├── notes.css
│   │   ├── project_tasks.css
│   │   ├── projects.css
│   │   ├── reports.css
│   │   ├── sign_in.css
│   │   ├── sign_up.css
│   │   └── tasks.css
│   ├── image/
│   ├── js/
│   │   ├── auth.js
│   │   ├── notes.js
│   │   ├── projects.js
│   │   ├── script.js
│   │   └── tasks.js
│   └── favicon.ico
├── templates/
│   ├── about.html
│   ├── base.html
│   ├── calendar.html
│   ├── dashboard.html
│   ├── data_transfer.html
│   ├── notes.html
│   ├── project_tasks.html
│   ├── projects.html
│   ├── reports.html
│   ├── sign_in.html
│   ├── sign_up.html
│   └── tasks.html
├── .env.example
├── .gitattributes
├── .gitignore
├── database.py
├── LICENSE
├── main.py
└── requirements.txt
```
