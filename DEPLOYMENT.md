# Deployment Checklist

## Render

1. Push this repository to GitHub.
2. In Render, create a new Web Service from the GitHub repository.
3. Use:

```text
Python Version: 3.12.10
Build Command: pip install -r requirements.txt
Start Command: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
Health Check Path: /health
```

If Render still shows Python 3.14 in the deploy logs, add this environment variable in the Render dashboard:

```text
PYTHON_VERSION=3.12.10
```

4. After deploy, open:

```text
https://YOUR-APP.onrender.com/health
```

## RapidAPI

Use the deployed base URL as the target URL.

Recommended public endpoint:

```text
GET /api/v1/check?domain=example.com
```

Keep the older path endpoint available too:

```text
GET /api/v1/domain/{domain}
```
