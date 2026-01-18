# RandaFrame API Documentation

**Version:** 1.0.0  
**Base URL:** `http://localhost:8000`  
**Description:** Independent Bridge API for NIN Validation Services

## Overview

RandaFrame API is an independent middleware service that provides a clean REST interface for NIN (National Identity Number) validation. It abstracts the complexity of encryption and external NIN API communication, offering clients a simple, well-documented REST API.

### Key Features

- 🔐 Automatic encryption/decryption handling
- 🎫 JWT-based authentication
- 💰 Wallet and transaction management
- 🆔 NIN validation services
- 📖 Auto-generated OpenAPI documentation

### Architecture

RandaFrame API sits between clients and the NIN Validation API:

```
Client Application  ◄──REST──►  RandaFrame API  ◄──AES-256/CBC──►  NIN Validation API
                    (JSON)                         (Encrypted)
```

## Authentication

Most endpoints require authentication using Bearer tokens. Obtain a token by calling the login endpoint.

### Getting Started

1. **Register a user** via `/api/auth/register`
2. **Login** via `/api/auth/login` to receive an `access_token`
3. **Use the token** in the `Authorization` header for protected endpoints:
   ```
   Authorization: Bearer <your_access_token>
   ```

## API Endpoints

### Base Endpoints

#### GET `/`
Root endpoint with API information.

**Response:**
```json
{
  "name": "RandaFrame API",
  "version": "1.0.0",
  "description": "Independent Bridge API for NIN Validation Services",
  "documentation": "/docs",
  "status": "operational"
}
```

#### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "RandaFrame API"
}
```

---

## Authentication Endpoints

### POST `/api/auth/register`
Register a new user account.

**Authentication:** Not required

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "firstname": "John",
  "lastname": "Doe",
  "username": "johndoe",
  "dob": "1990-01-15",
  "gender": "Male",
  "address": "123 Main Street",
  "state": "Lagos",
  "phone": "08012345678",
  "account_level": "2",
  "ip_addresses": ["127.0.0.1", "::1"]
}
```

**Required Fields:**
- `email`: Valid email address
- `password`: Minimum 6 characters
- `firstname`: User's first name
- `lastname`: User's last name
- `username`: Unique username
- `dob`: Date of birth (YYYY-MM-DD format)
- `gender`: "Male" or "Female"
- `address`: Physical address
- `state`: State of residence
- `phone`: Phone number
- `account_level`: Account level (default: "2")
- `ip_addresses`: Array of IP addresses for whitelisting

**Success Response (200):**
```json
{
  "status": 200,
  "message": "Account created successfully."
}
```

**Error Response (500):**
```json
{
  "detail": "Registration failed: <error_message>"
}
```

---

### POST `/api/auth/login`
Authenticate user and receive access token.

**Authentication:** Not required

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "securePassword123"
}
```

**Success Response (200):**
```json
{
  "status": 200,
  "message": "Login Successful",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "username": "johndoe",
      "name": "John Doe",
      "email": "user@example.com"
    }
  }
}
```

**Error Response (401):**
```json
{
  "detail": "Login failed: Invalid credentials"
}
```

**Usage:**
Store the `access_token` and include it in subsequent requests:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## Wallet Endpoints

### POST `/api/wallet/balance`
Get user's wallet balance (validation units).

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "username": "johndoe"
}
```

**Success Response (200):**
```json
{
  "status": "00",
  "message": "Successful",
  "data": [
    {
      "username": "johndoe",
      "validation_units": 150
    }
  ]
}
```

**Error Response (401):**
```json
{
  "detail": "Authorization header missing"
}
```

---

### POST `/api/wallet/transactions`
Get user's transaction history.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "username": "johndoe"
}
```

**Success Response (200):**
```json
{
  "status": "00",
  "message": "Successful",
  "data": [
    {
      "type": "NIN VALIDATION",
      "transaction_id": "768790591421010",
      "source_acct": "johndoe",
      "narration": "Third-party NIN validation by johndoe for NGN 1",
      "amount": "1.00",
      "charges": "0.00",
      "response_code": "00",
      "payment_mode": "vuvaa",
      "created": "2025-06-20 14:21:35",
      "payment_feedback": null,
      "validation_units_before": 151,
      "validation_units_after": 150,
      "status": "successful"
    }
  ]
}
```

**Transaction Status Codes:**
- `00`: Successful
- `51`: Insufficient funds
- `99`: Incomplete

---

## NIN Validation Endpoint

### POST `/api/nin/verify`
Validate a National Identity Number and retrieve personal information.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "username": "johndoe",
  "nin": "98765432109"
}
```

**Test NINs for Demo:**
- `98765432109`
- `09876543210`
- `45612378903`

**Success Response (200):**
```json
{
  "status": 200,
  "message": "Success.",
  "data": {
    "transaction_id": "768790591648006",
    "fname": "LUCY",
    "mname": "AMALACHUKWU",
    "lname": "OKOYEAGU",
    "dob": "11-11-1995",
    "phone": "08181986163",
    "stateOfOrigin": "Anambra",
    "lgaOfOrigin": "Idemili North",
    "town": "OGIDI",
    "residenceAdress": "14A NEW ROAD",
    "residenceTown": "SATALLITE",
    "residenceState": "Lagos",
    "residenceLga": "Amuwo-Odofin",
    "image": "/9j/4AAQSkZJRgABAgAAAQABAAD...",
    "validation_units_before": 150,
    "validation_units_after": 149
  }
}
```

**Response Fields:**
- `transaction_id`: Unique transaction identifier
- `fname`: First name
- `mname`: Middle name
- `lname`: Last name
- `dob`: Date of birth (DD-MM-YYYY)
- `phone`: Phone number
-  `stateOfOrigin`: State of origin
- `lgaOfOrigin`: Local Government Area of origin
- `town`: Town of origin
- `residenceAdress`: Current residential address
- `residenceTown`: Current residential town
- `residenceState`: Current residential state
- `residenceLga`: Current residential LGA
- `image`: Base64-encoded JPEG photograph
- `validation_units_before`: Units before transaction
- `validation_units_after`: Units after transaction

**Cost:** 1 validation unit per verification

---

## Error Handling

### HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request |
| 401 | Unauthorized (missing or invalid token) |
| 500 | Internal Server Error |

### Error Response Format

```json
{
  "detail": "Error description message"
}
```

### Common Errors

1. **Missing Authorization Header**
   ```json
   {
     "detail": "Authorization header missing"
   }
   ```

2. **Invalid Authorization Format**
   ```json
   {
     "detail": "Invalid authorization format. Use 'Bearer <token>'"
   }
   ```

3. **Insufficient Validation Units**
   ```json
   {
     "status": "51",
     "message": "Insufficient funds in vuvaa wallet"
   }
   ```

---

## Integration Examples

### JavaScript/Node.js

```javascript
const axios = require('axios');

const API_BASE = 'http://localhost:8000';
let accessToken = '';

// Register
async function register() {
  const response = await axios.post(`${API_BASE}/api/auth/register`, {
    email: 'user@example.com',
    password: 'password123',
    firstname: 'John',
    lastname: 'Doe',
    username: 'johndoe',
    dob: '1990-01-15',
    gender: 'Male',
    address: '123 Main St',
    state: 'Lagos',
    phone: '08012345678',
    account_level: '2',
    ip_addresses: ['127.0.0.1']
  });
  return response.data;
}

// Login
async function login() {
  const response = await axios.post(`${API_BASE}/api/auth/login`, {
    username: 'johndoe',
    password: 'password123'
  });
  accessToken = response.data.data.access_token;
  return response.data;
}

// Verify NIN
async function verifyNIN(nin) {
  const response = await axios.post(
    `${API_BASE}/api/nin/verify`,
    {
      username: 'johndoe',
      nin: nin
    },
    {
      headers: {
        'Authorization': `Bearer ${accessToken}`
      }
    }
  );
  return response.data;
}

// Usage
(async () => {
  await login();
  const result = await verifyNIN('98765432109');
  console.log(result);
})();
```

### Python

```python
import requests

API_BASE = 'http://localhost:8000'
access_token = ''

def login():
    global access_token
    response = requests.post(f'{API_BASE}/api/auth/login', json={
        'username': 'johndoe',
        'password': 'password123'
    })
    data = response.json()
    access_token = data['data']['access_token']
    return data

def verify_nin(nin):
    headers = {
        'Authorization': f'Bearer {access_token}'
    }
    response = requests.post(
        f'{API_BASE}/api/nin/verify',
        json={'username': 'johndoe', 'nin': nin},
        headers=headers
    )
    return response.json()

# Usage
login()
result = verify_nin('98765432109')
print(result)
```

### cURL

```bash
# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"johndoe","password":"password123"}'

# Verify NIN (use token from login response)
curl -X POST http://localhost:8000/api/nin/verify \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_token>" \
  -d '{"username":"johndoe","nin":"98765432109"}'
```

---

## Interactive API Documentation

RandaFrame API includes auto-generated interactive documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

Use these interfaces to:
- Explore all endpoints
- Test API calls directly
- View request/response schemas
- Download OpenAPI specification

---

## Rate Limiting

Currently, no rate limiting is implemented. For production deployment, it's recommended to add:
- Per-user rate limits
- IP-based throttling
- Request quotas

---

## CORS Configuration

CORS is configured to allow requests from:
- `http://localhost:3000`
- `http://localhost:5174`
- `http://127.0.0.1:3000`
- `http://127.0.0.1:5174`

Modify `ALLOWED_ORIGINS` in `.env` to add more origins.

---

## Security Best Practices

1. **Production Deployment:**
   - Use HTTPS only
   - Change encryption keys from demo values
   - Implement rate limiting
   - Add request validation
   - Use environment-specific configurations

2. **Token Management:**
   - Tokens expire after 3 hours
   - Store tokens securely (httpOnly cookies recommended)
   - Never expose tokens in URLs
   - Implement token refresh mechanism

3. **Data Protection:**
   - All sensitive data is encrypted before transmission to NIN API
   - No sensitive data is logged
   - Implement data retention policies

---

## Support & Contact

For technical support or questions:
- API Issues: Contact system administrator
- Integration Help: See examples above
- Feature Requests: Submit to development team

---

## Changelog

### Version 1.0.0 (Current)
- Initial release
- Authentication endpoints
- Wallet management
- NIN validation
- Auto-generated documentation
- CORS support

---

**© 2026 RandaFrame System - All Rights Reserved**
