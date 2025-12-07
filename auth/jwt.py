import os
from datetime import datetime, timedelta, timezone
import jwt
from dotenv import load_dotenv

load_dotenv()

ALGORITHM = "HS256"
DEFAULT_EXP_HOURS = 12


def _secret() -> str:
    secret = os.getenv("JWT_SECRET_KEY") or os.getenv("FLASK_SECRET_KEY")
    if not secret:
        raise RuntimeError("JWT_SECRET_KEY or FLASK_SECRET_KEY must be set in .env")
    return secret


def _exp_hours() -> int:
    try:
        return int(os.getenv("JWT_EXPIRE_HOURS", DEFAULT_EXP_HOURS))
    except ValueError:
        return DEFAULT_EXP_HOURS


def sign_auth_token(user_id: int, username: str, is_admin: bool) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": user_id,
        "username": username,
        "is_admin": is_admin,
        "iat": now,
        "exp": now + timedelta(hours=_exp_hours()),
    }
    return jwt.encode(payload, _secret(), algorithm=ALGORITHM)


def verify_auth_token(token: str):
    return jwt.decode(token, _secret(), algorithms=[ALGORITHM])