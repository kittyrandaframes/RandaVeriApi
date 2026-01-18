"""
Authentication routes for RandaFrame API
"""
from fastapi import APIRouter, HTTPException, status
from ..models import CreateUserRequest, LoginRequest, LoginResponse
from ..nin_client import nin_api_client
from ..config import settings

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=dict)
async def register_user(user_data: CreateUserRequest):
    """
    Register a new user account
    
    Creates a new user in the NIN Validation system with the provided details.
    IP addresses are automatically set for localhost testing.
    """
    try:
        # Prepare data for NIN API
        nin_data = {
            "email": user_data.email,
            "password": user_data.password,
            "firstname": user_data.firstname,
            "lastname": user_data.lastname,
            "username": user_data.username,
            "dob": user_data.dob,
            "gender": user_data.gender,
            "address": user_data.address,
            "state": user_data.state,
            "phone": user_data.phone,
            "account_level": user_data.account_level,
            "enterprise_id": settings.enterprise_id,
            "ip_addresses": user_data.ip_addresses
        }
        
        # Call NIN API
        result = await nin_api_client.send_encrypted_request(
            endpoint="/create_user",
            data=nin_data
        )
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )


@router.post("/login", response_model=dict)
async def login_user(credentials: LoginRequest):
    """
    Authenticate user and receive access token
    
    Returns an access token that should be used for all subsequent
    authenticated API calls.
    """
    try:
        # Prepare login data
        login_data = {
            "username": credentials.username,
            "password": credentials.password
        }
        
        # Call NIN API
        result = await nin_api_client.send_encrypted_request(
            endpoint="/login",
            data=login_data
        )
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Login failed: {str(e)}"
        )
