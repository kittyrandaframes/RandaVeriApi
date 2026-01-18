# RandaFrame System

Complete three-tier NIN (National Identity Number) validation system with independent bridge API and premium React frontend.

## System Architecture

```
┌─────────────────┐       ┌──────────────────┐       ┌───────────────────┐
│  React Client   │◄─────►│  RandaFrame API  │◄─────►│  NIN Validation   │
│   (Browser)     │   B   │  (Independent)   │   A   │      API          │
└─────────────────┘       └──────────────────┘       └───────────────────┘
```

**Connection A**: AES-256-CBC encrypted communication with Bearer token authentication  
**Connection B**: REST API with standard JSON responses

## Features

- 🔐 **Secure Authentication**: User registration and login with JWT tokens
- 💰 **Wallet Management**: Track validation units and transaction history
- 🆔 **NIN Validation**: Verify National Identity Numbers and retrieve personal information
- 🎨 **Premium UI**: Glassmorphism design with dark theme and smooth animations
- 🔒 **End-to-End Encryption**: AES-256-CBC encryption for all sensitive data
- 📱 **Responsive**: Works perfectly on desktop and mobile devices

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Install Python dependencies**:
   ```bash
   cd C:/Users/Ontop/Desktop/Python_Projects/RandaFrame
   pip install -r requirements.txt
   ```

2. **Configure environment variables** (already set in `.env`):
   - Demo credentials are pre-configured
   - Modify `.env` for production use

3. **Start the RandaFrame API server**:
   ```bash
   python -m uvicorn app.main:app --reload --port 8000
   ```

   API will be available at: `http://localhost:8000`  
   API Documentation: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to client directory**:
   ```bash
   cd client
   ```

2. **Install dependencies** (if not already done):
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm run dev
   ```

   Client will be available at: `http://localhost:5174`

## Usage

### 1. Register an Account
- Navigate to `http://localhost:5174`
- Click "Register here"
- Fill in all required fields
- Submit to create account

### 2. Login
- Use your credentials to login
- Receive access token automatically

### 3. Check Wallet Balance
- View your validation units on the dashboard sidebar

### 4. Validate a NIN
- Enter an 11-digit NIN in the validation form
- **Test NINs**: `98765432109`, `09876543210`, `45612378903`
- Click "Verify NIN"
- View complete personal information including photo

### 5. View Transaction History
- Scroll down on dashboard to see all transactions
- Each validation consumes 1 unit from your wallet

## API Documentation

For detailed RandaFrame API documentation, see [RANDAFRAME_API_DOCUMENTATION.md](./RANDAFRAME_API_DOCUMENTATION.md)

## Project Structure

```
RandaFrame/
├── app/                          # Backend API
│   ├── __init__.py
│   ├── main.py                   # FastAPI application entry point
│   ├── config.py                 # Configuration management
│   ├── crypto.py                 # AES-256-CBC encryption utilities
│   ├── models.py                 # Pydantic models
│   ├── nin_client.py             # NIN API client
│   └── routes/                   # API routes
│       ├── __init__.py
│       ├── auth.py               # Authentication endpoints
│       ├── wallet.py             # Wallet endpoints
│       └── nin.py                # NIN validation endpoints
├── client/                        # React Frontend
│   ├── src/
│   │   ├── components/           # Reusable components
│   │   ├── context/              # React contexts
│   │   ├── pages/                # Page components
│   │   ├── services/             # API service layer
│   │   ├── styles/               # Global styles
│   │   └── App.jsx               # Main app component
│   └── package.json
├── requirements.txt               # Python dependencies
├── .env                          # Environment configuration
├── README.md                     # This file
└── RANDAFRAME_API_DOCUMENTATION.md  # API documentation
```

## Technologies Used

### Backend
- **FastAPI**: Modern, fast web framework
- **Pycryptodome**: AES-256-CBC encryption
- **HTTPX**: Async HTTP client
- **Pydantic**: Data validation
- **Uvicorn**: ASGI server

### Frontend
- **React 18**: UI library
- **React Router**: Navigation
- **Axios**: HTTP client
- **Vite**: Build tool
- **Custom CSS**: Premium glassmorphism styling

## Configuration

### Environment Variables

Edit `.env` to configure:

```env
NIN_API_BASE_URL=http://premiere.vuvaa.com/demo/NIN_Validation/nin_processor
ENCRYPTION_KEY=FD!-F=15B46BAD21
ENCRYPTION_IV=0123456789012345
ENTERPRISE_ID=Fgwzi7hZtWU
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5174
```

## Security Notes

- Demo credentials are included for testing
- For production, use proper encryption keys
- Implement rate limiting
- Use HTTPS in production
- Store access tokens securely

## Troubleshooting

### Backend not starting
- Ensure all Python dependencies are installed
- Check port 8000 is not in use
- Verify `.env` file exists

### Frontend not connecting to backend
- Ensure backend is running on port 8000
- Check CORS configuration in `app/main.py`
- Verify API_BASE_URL in `client/src/services/api.js`

### NIN validation failing
- Ensure you're using test NINs for demo
- Check access token is being sent
- Verify wallet has sufficient units

## License

Proprietary - RandaFrame System

## Support

For technical support, contact the system administrator.
