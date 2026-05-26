"""Authentication routes for the local Self-Hosted portal.

These pass through to api.randaverify.com /v1/login and /v1/org/users.
The local portal holds no user state of its own.
"""
from fastapi import APIRouter, Header, HTTPException, status
from typing import Optional

from ..models import CreateUserRequest, LoginRequest
from ..nin_client import api_client

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


def _extract_bearer(authorization: Optional[str]) -> str:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing or malformed. Use 'Bearer <token>'.",
        )
    return authorization.split(" ", 1)[1].strip()


@router.post("/login")
async def login_user(credentials: LoginRequest):
    """Forward to POST /v1/login.

    Upstream returns `{access_token, token_type, require_password_change}`.
    The token is OAuth2 Bearer and must be sent on every subsequent
    /api/wallet/* and /api/nin/* call.
    """
    # /v1/login uses OAuth2PasswordRequestForm — form-encoded, not JSON.
    return await api_client.request(
        "POST",
        "/login",
        data={"username": credentials.username, "password": credentials.password},
    )


@router.post("/register")
async def register_user(
    user_data: CreateUserRequest,
    authorization: Optional[str] = Header(None),
):
    """Create a user under the caller's org by wrapping POST /v1/org/users.

    Requires the caller's Authorization header to carry an org-admin Bearer
    token (one issued by /api/auth/login for a user with `org_admin` in
    their role). Anonymous registration is intentionally not supported —
    users are created by the org admin, not by themselves.
    """
    token = _extract_bearer(authorization)

    # /v1/org/users takes a flat dict, no Pydantic schema on the upstream side.
    payload = user_data.model_dump(exclude_none=True)
    return await api_client.request(
        "POST",
        "/org/users",
        json=payload,
        access_token=token,
    )
