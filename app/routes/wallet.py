"""Wallet routes for the local Self-Hosted portal.

`/api/wallet/balance` derives balance from `GET /v1/me` (the upstream
includes wallet info on every authenticated user response). `/api/wallet/transactions`
forwards to `GET /v1/transactions` directly.

Both routes are POST in the existing surface (so the React client doesn't
need adjustments) — the body is ignored beyond auth; the token is the
identity source.
"""
from fastapi import APIRouter, Header, HTTPException, status
from typing import Any, Dict, Optional

from ..nin_client import api_client

router = APIRouter(prefix="/api/wallet", tags=["Wallet"])


def _extract_bearer(authorization: Optional[str]) -> str:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing or malformed. Use 'Bearer <token>'.",
        )
    return authorization.split(" ", 1)[1].strip()


@router.post("/balance")
async def get_wallet_balance(
    payload: Optional[Dict[str, Any]] = None,
    authorization: Optional[str] = Header(None),
):
    """Return the caller's wallet balance.

    Derives `validation_units` from /v1/me — for org admins this is the
    org wallet; for regular team members it's their personal allocation
    carved from the org wallet at user-creation time.
    """
    token = _extract_bearer(authorization)
    me = await api_client.request("GET", "/me", access_token=token)

    # /v1/me returns the spendable balance as `units` already (org wallet
    # for admins, personal allocation for team members). Keep both fields
    # so the React client can display whichever it prefers.
    return {
        "status": "success",
        "data": {
            "username": me.get("username"),
            "validation_units": me.get("units", 0),
            "units_balance": me.get("units_balance", 0),
            "org_wallet_units": me.get("org_wallet_units", 0),
            "uses_org_wallet": me.get("uses_org_wallet", False),
        },
    }


@router.post("/transactions")
async def get_transaction_history(
    payload: Optional[Dict[str, Any]] = None,
    authorization: Optional[str] = Header(None),
):
    """Return the caller's transaction history via GET /v1/transactions.

    Upstream auto-scopes the response: org-admins see the whole org's
    transactions + activity log; regular users see only their own.
    """
    token = _extract_bearer(authorization)
    transactions = await api_client.request("GET", "/transactions", access_token=token)
    return {"status": "success", "data": transactions}
