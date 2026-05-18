# RapidAPI Listing Draft

## API name

Domain Email Security Checker

## Short description

Check any domain's MX, SPF, and DMARC setup with one simple API call.

## Long description

Domain Email Security Checker helps developers validate whether a domain is ready to send and receive email safely. It checks public DNS records for MX, SPF, and DMARC, then returns a simple score and practical recommendations.

Useful for SaaS onboarding, email platforms, CRM enrichment, domain audits, lead qualification, and internal security tools.

## Endpoint

### Check domain email security

```http
GET /api/v1/check?domain=example.com
```

Query parameters:

```text
domain: example.com
```

## Example request

```bash
curl https://YOUR-RAPIDAPI-HOST/api/v1/domain/example.com \
  -H "X-RapidAPI-Key: YOUR_KEY" \
  -H "X-RapidAPI-Host: YOUR_HOST"
```

Alternative:

```bash
curl "https://YOUR-RAPIDAPI-HOST/api/v1/check?domain=example.com" \
  -H "X-RapidAPI-Key: YOUR_KEY" \
  -H "X-RapidAPI-Host: YOUR_HOST"
```

## Pricing

Free:

```text
100 requests/month
$0
```

Pro:

```text
10,000 requests/month
$5/month
```

Ultra:

```text
100,000 requests/month
$15/month
```

## Example use cases

- Check customer domains during SaaS onboarding
- Detect missing SPF or DMARC records
- Build email deliverability dashboards
- Enrich lead or account data
- Audit domains before sending campaigns

## Suggested tags

domain, dns, email, spf, dmarc, mx, security, deliverability
