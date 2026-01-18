"""
Wallet management routes for RandaFrame API
"""
from fastapi import APIRouter, HTTPException, Header, status
from typing import Optional
from ..models import GetWalletRequest, WalletResponse, TransactionHistoryRequest, TransactionHistoryResponse
from ..nin_client import nin_api_client

router = APIRouter(prefix="/api/wallet", tags=["Wallet"])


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


@router.post("/balance", response_model=dict)
async def get_wallet_balance(
    request: GetWalletRequest,
    authorization: Optional[str] = Header(None)
):
    """
    Get user's wallet balance
    
    Returns the number of validation units available in the user's wallet.
    Requires authentication.
    """
    try:
        token = extract_token(authorization)
        
        # Prepare request data
        wallet_data = {
            "username": request.username
        }
        
        # Call NIN API
        result = await nin_api_client.send_encrypted_request(
            endpoint="/get_wallet_details",
            data=wallet_data,
            access_token=token
        )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve wallet balance: {str(e)}"
        )


@router.post("/transactions", response_model=dict)
async def get_transaction_history(
    request: TransactionHistoryRequest,
    authorization: Optional[str] = Header(None)
):
    """
    Get user's transaction history
    
    Returns a list of all transactions for the user's account.
    Requires authentication.
    """
    try:
        token = extract_token(authorization)
        
        # Prepare request data
        transaction_data = {
            "username": request.username
        }
        
        # Call NIN API
        result = await nin_api_client.send_encrypted_request(
            endpoint="/transaction_history",
            data=transaction_data,
            access_token=token
        )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve transaction history: {str(e)}"
        )
