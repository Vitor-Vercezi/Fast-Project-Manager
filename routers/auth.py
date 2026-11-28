import hashlib
import hmac
import os
import sqlite3
from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from database import get_connection


router = APIRouter()
templates = Jinja2Templates(directory="templates")

_SCRYPT_N = 16384
_SCRYPT_R = 8
_SCRYPT_P = 1
_SCRYPT_DKLEN = 32


def hash_password(password: str) -> str:
    """Hash a plaintext password using scrypt and a random 16-byte salt."""
    salt = os.urandom(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_SCRYPT_DKLEN,
    )
    return f"scrypt${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored scrypt hash."""
    parts = stored_hash.split("$")
    if len(parts) != 3 or parts[0] != "scrypt":
        return False

    try:
        salt = bytes.fromhex(parts[1])
        expected_digest = bytes.fromhex(parts[2])
    except ValueError:
        return False

    actual_digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=len(expected_digest),
    )
    return hmac.compare_digest(actual_digest, expected_digest)


@router.post("/signup")
async def sign_up(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...)
):
    if password != confirm_password:
        return templates.TemplateResponse(request=request, name="sign_up.html", context={"request": request, "error": "As senhas não coincidem."})

    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        password_hash = hash_password(password)
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password_hash))
        conn.commit()
        return RedirectResponse(url="/", status_code=303)
    except sqlite3.IntegrityError:
        return templates.TemplateResponse(request=request, name="sign_up.html", context={"request": request, "error": "Usuário já existe."})
    finally:
        if conn:
            conn.close()


@router.post("/signin", response_class=HTMLResponse)
async def sign_in(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, password FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()

        if user and verify_password(password, user[1]):
            request.session["username"] = username
            request.session["user_id"] = int(user[0])
            return RedirectResponse(url="/dashboard", status_code=303)
        else:
            return templates.TemplateResponse(request=request, name="sign_in.html", context={"request": request, "error": "Usuário ou senha incorretos."})
    except sqlite3.Error:
        return templates.TemplateResponse(request=request, name="sign_in.html", context={"request": request, "error": "Erro ao realizar sign-in."})
    finally:
        if conn:
            conn.close()


@router.get("/signout")
async def sign_out(request: Request):
    request.session.clear()
    return RedirectResponse(url="/", status_code=303)
