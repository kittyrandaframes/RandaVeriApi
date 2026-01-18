"""
NIN validation routes for RandaFrame API
"""
from fastapi import APIRouter, HTTPException, Header, status
from typing import Optional
from ..models import VerifyNINRequest, VerifyNINResponse
from ..nin_client import nin_api_client

router = APIRouter(prefix="/api/nin", tags=["NIN Validation"])


def extract_token(authorization: Optional[str]) -> str:
    """Extract Bearer token from Authorization header"""
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing"
        )
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization format. Use 'Bearer <token>'"
        )
    
    return authorization.replace("Bearer ", "")


@router.post("/verify", response_model=dict)
async def verify_nin(
    request: VerifyNINRequest,
    authorization: Optional[str] = Header(None)
):
    """
    Validate a National Identity Number (NIN)
    
    Validates the provided NIN and returns associated personal information
    including profile photo. This operation consumes 1 validation unit from
    the user's wallet.
    
    Requires authentication.
    
    Sample NINs for testing: '98765432109', '09876543210', '45612378903'
    """
    try:
        token = extract_token(authorization)
        
        # Prepare request data
        nin_data = {
            "username": request.username,
            "nin": request.nin
        }
        
        # Call NIN API
        result = await nin_api_client.send_encrypted_request(
            endpoint="/verify_nin",
            data=nin_data,
            access_token=token
        )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"NIN verification failed: {str(e)}"
        )
