# Domain Email Security API

A small FastAPI service designed as a first RapidAPI marketplace product.

It checks a domain's public DNS records and returns practical email-security signals:

- MX records
- SPF record presence
- DMARC policy
- Basic deliverability/security score
- Plain-English recommendations

## Why this is a good first API

This API is cheap to run, does not require a paid data source, and gives developers a clear reason to subscribe: validating customer domains, onboarding SaaS users, checking sender setup, or enriching CRM records.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Try:

```text
http://127.0.0.1:8000/api/v1/check?domain=example.com
```

## RapidAPI endpoint

Publish this endpoint:

```text
GET /api/v1/check?domain=example.com
```

The path endpoint is also available for simple domain-only calls:

```text
GET /api/v1/domain/{domain}
```

Example response:

```json
{
  "domain": "example.com",
  "mx": {
    "present": true,
    "records": ["0 ."]
  },
  "spf": {
    "present": true,
    "record": "v=spf1 -all"
  },
  "dmarc": {
    "present": true,
    "record": "v=DMARC1;p=reject;sp=reject;adkim=s;aspf=s",
    "policy": "reject"
  },
  "score": 100,
  "recommendations": []
}
```

## Suggested RapidAPI pricing

Start simple:

- Free: 100 requests/month
- Pro: $5/month for 10,000 requests/month
- Ultra: $15/month for 100,000 requests/month

Improve pricing after you see usage.

## Test

```powershell
pytest -q
```

## Daily API challenge

Use this pattern every day:

1. Pick a narrow audience.
2. Solve one repeatable task.
3. Ship 1 to 3 endpoints.
4. Add examples and clear error messages.
5. Publish with a free tier.
