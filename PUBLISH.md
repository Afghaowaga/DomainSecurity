# Publish Checklist

## GitHub

1. Create a new GitHub repository named:

```text
domain-email-security-api
```

2. Push this local repo:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/domain-email-security-api.git
git push -u origin main
```

## Deployment

Recommended first host: Render free web service.

Settings:

```text
Python Version: 3.12.10
Build Command: pip install -r requirements.txt
Start Command: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
Health Check Path: /health
```

If the logs still show Python 3.14, set this Render environment variable:

```text
PYTHON_VERSION=3.12.10
```

Health check:

```text
https://YOUR-APP.onrender.com/health
```

## RapidAPI

Create a new API and set the target/base URL to your deployed app URL.

Primary endpoint:

```text
GET /api/v1/check
```

Parameter:

```text
domain
```

Example:

```text
/api/v1/check?domain=example.com
```

Recommended pricing:

```text
Free: 100 requests/month
Pro: $5/month for 10,000 requests/month
Ultra: $15/month for 100,000 requests/month
```

Copy the marketplace text from `rapidapi-listing.md`.
