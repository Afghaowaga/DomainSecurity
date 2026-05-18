from fastapi import FastAPI, HTTPException, Path, Query

from app.services.domain_email_security import analyze_domain

app = FastAPI(
    title="Domain Email Security API",
    version="1.0.0",
    description="Check MX, SPF, and DMARC setup for a domain.",
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "name": "Domain Email Security API",
        "docs": "/docs",
        "primary_endpoint": "/api/v1/check?domain=example.com",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/check")
def check_domain_email_security(
    domain: str = Query(
        ...,
        description="Domain or website URL to check, such as example.com or https://example.com",
        min_length=3,
        max_length=253,
    )
) -> dict:
    try:
        return analyze_domain(domain)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/v1/domain/{domain}")
def domain_email_security(
    domain: str = Path(
        ...,
        description="Domain to check, such as example.com",
        min_length=3,
        max_length=253,
    )
) -> dict:
    try:
        return analyze_domain(domain)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
