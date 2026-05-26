"""HTTP client for the upstream RandaVerify API (api.randaverify.com).

Previously this file wrapped the Vuvaa NIN bridge with AES-256-CBC envelope
encryption. RandaVerify's hosted backend uses plain JSON + Bearer JWT, so the
envelope is gone. The local /api/* routes still expose the same surface to the
customer's frontend; only the upstream protocol changed.
"""
import httpx
from fastapi import HTTPException
from typing import Any, Dict, Optional

from .config import settings


class RandaVerifyAPIClient:
    """Thin async wrapper over httpx for calls to api.randaverify.com/v1.

    The class intentionally exposes one generic `request` method rather than
    per-endpoint helpers — adding a new upstream endpoint should be a one-line
    change in the calling route, not a new method here.
    """

    def __init__(self) -> None:
        self.base_url = settings.randaverify_api_base_url.rstrip("/")
        self.timeout = 30.0

    async def request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        access_token: Optional[str] = None,
    ) -> Any:
        """Send a request to api.randaverify.com and return the parsed JSON body.

        Propagates upstream HTTP status codes via HTTPException so a 401 / 402
        / 4xx / 5xx surfaces to the caller's frontend with the same semantics
        as if they'd hit api.randaverify.com directly. Network errors map to
        502, timeouts to 504.
        """
        headers: Dict[str, str] = {"Accept": "application/json"}
        if access_token:
            headers["Authorization"] = f"Bearer {access_token}"

        url = f"{self.base_url}{path}"
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.request(
                    method,
                    url,
                    json=json,
                    data=data,
                    params=params,
                    headers=headers,
                )
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="RandaVerify API timed out")
        except httpx.HTTPError as exc:
            raise HTTPException(status_code=502, detail=f"RandaVerify API unreachable: {exc}")

        if response.status_code >= 400:
            detail: Any
            try:
                upstream = response.json()
                detail = upstream.get("detail") if isinstance(upstream, dict) else upstream
            except Exception:
                detail = response.text or f"HTTP {response.status_code}"
            raise HTTPException(status_code=response.status_code, detail=detail or f"HTTP {response.status_code}")

        try:
            return response.json()
        except Exception:
            return {"raw": response.text}


# Module-level singleton; FastAPI routes import and reuse.
api_client = RandaVerifyAPIClient()
