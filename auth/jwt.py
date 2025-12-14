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
        "sub": str(user_id),  # JWT sub claim must be a string
        "username": username,
        "is_admin": is_admin,
        "iat": now,
        "exp": now + timedelta(hours=_exp_hours()),
    }
    return jwt.encode(payload, _secret(), algorithm=ALGORITHM)


def verify_auth_token(token: str):
    """
    Verify and decode JWT token.
    Note: PyJWT 2.10.0+ requires 'sub' claim to be a string.
    Old tokens with integer 'sub' will raise InvalidTokenError.
    We disable sub verification to handle old tokens, but this is not recommended for production.
    """
    try:
        # Try normal decode first (for new tokens with string 'sub')
        return jwt.decode(token, _secret(), algorithms=[ALGORITHM])
    except jwt.InvalidTokenError as e:
        error_str = str(e).lower()
        # If error is about subject type, try decoding without sub verification
        if "subject must be a string" in error_str or ("subject" in error_str and "string" in error_str):
            # Decode without verifying sub claim (for backward compatibility with old tokens)
            # This allows old tokens with integer 'sub' to be decoded
            # Note: This is a temporary workaround. Users should re-login to get new tokens.
            try:
                decoded = jwt.decode(
                    token, 
                    _secret(), 
                    algorithms=[ALGORITHM],
                    options={"verify_sub": False}
                )
                # Convert integer sub to string for consistency
                if isinstance(decoded.get("sub"), int):
                    decoded["sub"] = str(decoded["sub"])
                return decoded
            except Exception:
                # If still fails, raise original error
                raise jwt.InvalidTokenError("Token format is outdated. Please login again.")
        raise