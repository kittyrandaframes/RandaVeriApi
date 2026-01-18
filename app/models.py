"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Authentication Models
class CreateUserRequest(BaseModel):
    """User registration request"""
    email: str
    password: str = Field(..., min_length=6)
    firstname: str
    lastname: str
    username: str
    dob: str = Field(..., description="Date of birth (YYYY-MM-DD)")
    gender: str = Field(..., pattern="^(Male|Female)$")
    address: str
    state: str
    phone: str
    account_level: str = Field(default="2", description="Account level (1-5)")
    ip_addresses: List[str] = Field(default=["127.0.0.1", "::1"])


class LoginRequest(BaseModel):
    """User login request"""
    username: str
    password: str


class LoginResponse(BaseModel):
    """User login response"""
    status: int
    message: str
    data: dict


# Wallet Models
class GetWalletRequest(BaseModel):
    """Get wallet details request"""
    username: str


class WalletData(BaseModel):
    """Wallet information"""
    username: str
    validation_units: int


class WalletResponse(BaseModel):
    """Wallet details response"""
    status: str
    message: str
    data: List[WalletData]


# Transaction Models
class TransactionHistoryRequest(BaseModel):
    """Transaction history request"""
    username: str


class Transaction(BaseModel):
    """Single transaction"""
    type: str
    transaction_id: str
    source_acct: str
    narration: str
    amount: str
    charges: str
    response_code: str
    payment_mode: str
    created: str
    payment_feedback: Optional[str]
    validation_units_before: int
    validation_units_after: int
    status: str


class TransactionHistoryResponse(BaseModel):
    """Transaction history response"""
    status: str
    message: str
    data: List[Transaction]


# NIN Validation Models
class VerifyNINRequest(BaseModel):
    """NIN verification request"""
    username: str
    nin: str = Field(..., description="National Identity Number")


class NINData(BaseModel):
    """NIN validation result"""
    transaction_id: str
    fname: str
    mname: Optional[str]
    lname: str
    dob: str
    phone: str
    stateOfOrigin: str
    lgaOfOrigin: str
    town: str
    residenceAdress: str
    residenceTown: str
    residenceState: str
    residenceLga: str
    image: str
    validation_units_before: int
    validation_units_after: int


class VerifyNINResponse(BaseModel):
    """NIN verification response"""
    status: int
    message: str
    data: NINData


# Generic Models
class ErrorResponse(BaseModel):
    """Error response"""
    status: str
    message: str
    payment_feedback: Optional[str] = None


class SuccessResponse(BaseModel):
    """Generic success response"""
    status: str
    message: str
