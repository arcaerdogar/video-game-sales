"""Auth middleware to protect routes with JWT cookie validation."""
from flask import request, redirect, url_for
from auth.jwt import verify_auth_token
from flask import g

# Public routes that don't require authentication
PUBLIC_ROUTES = [
    "/",
    "/login",
    "/register",
    "/auth/action",
    "/healthcheck",
    "/static",
]


def is_public_route(path: str) -> bool:
    """Check if the current path is a public route."""
    # Exact match for most routes
    if path in PUBLIC_ROUTES:
        return True
    # Special handling for static files (allow /static/*)
    if path.startswith("/static/"):
        return True
    return False


def auth_middleware():
    """Middleware to check JWT cookie on every request."""
    # Skip auth check for public routes
    if is_public_route(request.path):
        return None
    
    # Get token from cookie
    token = request.cookies.get("access_token")
    
    # If no token, redirect to login with next parameter
    if not token:
        return redirect(url_for("auth.auth_login", next=request.path))
    
    # Verify token
    try:
        payload = verify_auth_token(token)
        # Store user info in request context (g) for use in routes
        
        g.current_user = {
            "user_id": payload.get("sub"),
            "username": payload.get("username"),
            "is_admin": payload.get("is_admin", False),
        }
        return None
    except Exception:
        # Token invalid or expired - redirect to login
        return redirect(url_for("auth.auth_login", next=request.path))
