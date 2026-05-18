# Domain Security API

Check a domain's public email security records with one simple API call.

The API returns MX, SPF, and DMARC results, plus a basic score and recommendations for missing or weak records.

## Endpoint

```http
GET /api/v1/check?domain=example.com
```

## Example Response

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

## Local Development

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

## Tests

```powershell
pytest -q
```

