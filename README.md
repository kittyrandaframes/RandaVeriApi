# RandaVerify Self-Hosted Portal

The customer-facing portal for **Self-Hosted** [RandaVerify](https://randaverify.com) integrations. Runs on your own infrastructure and proxies to RandaVerify's hosted API (`api.randaverify.com`).

```
┌──────────────┐    ┌─────────────────────────┐    ┌─────────────────────────┐
│ React client │───►│ This portal (FastAPI)   │───►│ api.randaverify.com     │
│ (browser)    │    │  /api/auth/login        │    │  /v1/login              │
│              │    │  /api/wallet/balance    │    │  /v1/me                 │
│              │    │  /api/wallet/transactions│   │  /v1/transactions       │
│              │    │  /api/nin/verify        │    │  /v1/verify-nin         │
└──────────────┘    └─────────────────────────┘    └─────────────────────────┘
                              your server                RandaVerify hosted
```

The portal holds **no NIN, wallet, or user data of its own** — it's a thin proxy. The hosted API at `api.randaverify.com` is the source of truth for everything: authentication, wallet balances, transaction history, NIN verifications.

## What you'll need from RandaVerify Ops

After your Self-Hosted purchase is confirmed, our ops team provisions:

1. **A RandaVerify org for your business** — created on api.randaverify.com.
2. **An admin username + one-time password** — issued to the email you used at checkout. You'll be required to change the password on first login.
3. **Your purchased units credited to the org wallet** — released once you confirm your portal is installed and running.

You then create additional users inside your portal (one per teammate who'll run verifications) by hitting `/api/auth/register` with your admin token.

## Prerequisites

- **Python 3.10+**
- **Node 18+** (for the React client in `client/`, if you use it)
- Network access from your server to `https://api.randaverify.com`

## Installation

### 1. Clone and install Python dependencies

```bash
git clone <your-fork-or-this-repo> randaveriapi
cd randaveriapi
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure your environment

```bash
cp .env.example .env
# Edit .env — the only value you typically need to set is ALLOWED_ORIGINS
# (your portal's frontend origins).
```

`RANDAVERIFY_API_BASE_URL` defaults to `https://api.randaverify.com/v1` and rarely needs changing.

### 3. Start the portal

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

OpenAPI docs at `http://localhost:8000/docs`. Health probe at `/health`.

### 4. (Optional) Start the React client

```bash
cd client
npm install
npm run dev          # http://localhost:5174
```

## Local API surface

| Method | Path | Body | Auth | Wraps |
|---|---|---|---|---|
| POST | `/api/auth/login` | `{username, password}` | none | `POST /v1/login` |
| POST | `/api/auth/register` | `{username, email, password, ...}` | Bearer (admin) | `POST /v1/org/users` |
| POST | `/api/wallet/balance` | `{}` | Bearer | `GET /v1/me` (derived) |
| POST | `/api/wallet/transactions` | `{}` | Bearer | `GET /v1/transactions` |
| POST | `/api/nin/verify` | `{nin, reason?}` | Bearer | `POST /v1/verify-nin` |

The portal mirrors `api.randaverify.com`'s HTTP status semantics — `401` for missing/expired tokens, `402` for an empty wallet, `403` for suspended users.

## Verifying your install

After the portal is up, run a smoke test against one of our fixture NINs (no units consumed):

```bash
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"YOUR_ADMIN_USERNAME","password":"YOUR_TEMP_PASSWORD"}' \
  | python -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')

curl -X POST http://localhost:8000/api/nin/verify \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"nin":"12345678901","reason":"corporate"}'
```

You should get back the fixture record (`fname: "SUMAILA"`, `lname: "AKOWE"`, etc.). Once that works, email **access@randaverify.com** with your Order ID and your purchased units will be released to your wallet.

## Documentation

- **[Self-Hosted onboarding](https://docs.randaverify.com/v1/getting-started/)** — overview, KYB requirements, auth flow
- **[Verification endpoints](https://docs.randaverify.com/v1/verification/overview/)** — every endpoint your portal exposes (under different paths), with curl / Python / Node examples
- **[Testing with fixture NINs](https://docs.randaverify.com/v1/testing/)** — exercise without consuming real units
- **[Support](https://docs.randaverify.com/v1/reference/support/)** — response-time SLAs

## Project structure

```
randaveriapi/
├── app/
│   ├── main.py             # FastAPI entry point
│   ├── config.py           # Settings (env-driven)
│   ├── nin_client.py       # httpx client for api.randaverify.com
│   ├── models.py           # Pydantic request models
│   └── routes/
│       ├── auth.py         # /api/auth/login, /api/auth/register
│       ├── wallet.py       # /api/wallet/balance, /api/wallet/transactions
│       └── nin.py          # /api/nin/verify
├── client/                 # Reference React frontend (optional)
├── requirements.txt
├── .env.example
└── README.md               # this file
```

## License

Maintained by RandaVerify. Contact **access@randaverify.com** for licence terms specific to your deployment.
