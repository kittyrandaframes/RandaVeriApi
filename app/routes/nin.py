"""NIN verification route for the local Self-Hosted portal.

Single endpoint: `POST /api/nin/verify` forwards to `POST /v1/verify-nin`.

The upstream requires a `reason` (one of the keys from /nimc-reasons).
We default it from settings.default_verification_reason when the caller
doesn't supply one, so the legacy frontend that only sends `{nin}` keeps
working. Pass `reason` explicitly to override per-call.
"""
from fastapi import APIRouter, Header, HTTPException, status
from typing import Optional

from ..config import settings
from ..models import VerifyNINRequest
from ..nin_client import api_client

router = APIRouter(prefix="/api/nin", tags=["NIN Validation"])


def _extract_bearer(authorization: Optional[str]) -> str:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing or malformed. Use 'Bearer <token>'.",
        )
    return authorization.split(" ", 1)[1].strip()


@router.post("/verify")
async def verify_nin(
    request: VerifyNINRequest,
    authorization: Optional[str] = Header(None),
):
    """Verify an 11-digit NIN via api.randaverify.com /v1/verify-nin.

    One unit is debited from the caller's wallet (org or personal,
    depending on role) on the upstream side. A 402 here means the caller
    is out of units.
    """
    token = _extract_bearer(authorization)
    reason = (request.reason or settings.default_verification_reason).strip()

    return await api_client.request(
        "POST",
        "/verify-nin",
        json={"nin": request.nin, "reason": reason},
        access_token=token,
    )
