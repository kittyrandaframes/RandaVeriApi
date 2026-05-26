"""Pydantic models for request/response validation on the local /api/* surface.

These models describe what the customer's frontend sends to THIS server.
Upstream response shapes from api.randaverify.com are passed through as dicts;
we don't re-validate them here because the upstream is the source of truth.
"""
from pydantic import BaseModel, Field
from typing import List, Optional


# ---- Authentication ------------------------------------------------------

class LoginRequest(BaseModel):
    """Posted to /api/auth/login. Forwarded as form data to /v1/login."""
    username: str
    password: str


class CreateUserRequest(BaseModel):
    """Posted to /api/auth/register by an org-admin caller.

    Wraps POST /v1/org/users on api.randaverify.com. Only the org-admin's
    Bearer token in the Authorization header may create users; this endpoint
    is NOT a self-registration form. Field names match what /v1/org/users
    expects so the proxy can pass straight through.
    """
    username: str
    email: str
    password: str = Field(..., min_length=8)
    telephone: Optional[str] = None
    full_name: Optional[str] = None
    # Role string — comma-separated permission keys (e.g. "IDENTITY"
    # or "org_admin,IDENTITY,WALLET"). Defaults on the upstream side.
    role: Optional[str] = None
    # Initial unit allocation carved from the org wallet for non-admin users.
    units_balance: int = 0


# ---- NIN verification ----------------------------------------------------

class VerifyNINRequest(BaseModel):
    """Posted to /api/nin/verify. Forwarded to /v1/verify-nin."""
    nin: str = Field(..., min_length=11, max_length=11, description="11-digit National Identity Number")
    # Optional — defaults to settings.default_verification_reason. Pick a key
    # from https://docs.randaverify.com/v1/ops/reasons/.
    reason: Optional[str] = None


# ---- Generic -------------------------------------------------------------

class ErrorResponse(BaseModel):
    detail: str


class SuccessResponse(BaseModel):
    status: str
    message: str
