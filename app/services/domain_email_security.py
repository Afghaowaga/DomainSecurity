import re
from urllib.parse import urlparse

import dns.exception
import dns.resolver

DOMAIN_PATTERN = re.compile(
    r"^(?=.{3,253}$)(?!-)([a-zA-Z0-9-]{1,63}\.)+[a-zA-Z]{2,63}$"
)


def analyze_domain(domain: str) -> dict:
    normalized_domain = _normalize_domain(domain)

    mx_records = _resolve_records(normalized_domain, "MX")
    txt_records = _resolve_records(normalized_domain, "TXT")
    dmarc_records = _resolve_records(f"_dmarc.{normalized_domain}", "TXT")

    spf_record = _first_matching_record(txt_records, "v=spf1")
    dmarc_record = _first_matching_record(dmarc_records, "v=DMARC1")
    dmarc_policy = _extract_dmarc_policy(dmarc_record)

    score = _score_domain(mx_records, spf_record, dmarc_policy)
    recommendations = _recommend(mx_records, spf_record, dmarc_policy)

    return {
        "domain": normalized_domain,
        "mx": {
            "present": bool(mx_records),
            "records": mx_records,
        },
        "spf": {
            "present": spf_record is not None,
            "record": spf_record,
        },
        "dmarc": {
            "present": dmarc_record is not None,
            "record": dmarc_record,
            "policy": dmarc_policy,
        },
        "score": score,
        "recommendations": recommendations,
    }


def _normalize_domain(domain: str) -> str:
    raw_domain = domain.strip().lower()
    parsed = urlparse(raw_domain if "://" in raw_domain else f"//{raw_domain}")
    normalized = (parsed.hostname or "").strip(".")

    if not DOMAIN_PATTERN.match(normalized):
        raise ValueError("Enter a valid domain, such as example.com.")

    return normalized


def _resolve_records(domain: str, record_type: str) -> list[str]:
    try:
        answers = dns.resolver.resolve(domain, record_type, lifetime=3)
    except (
        dns.resolver.NXDOMAIN,
        dns.resolver.NoAnswer,
        dns.resolver.NoNameservers,
        dns.exception.Timeout,
        dns.exception.DNSException,
    ):
        return []

    if record_type == "TXT":
        return ["".join(part.decode("utf-8") for part in answer.strings) for answer in answers]

    return [answer.to_text() for answer in answers]


def _first_matching_record(records: list[str], prefix: str) -> str | None:
    prefix_lower = prefix.lower()
    for record in records:
        if record.lower().startswith(prefix_lower):
            return record
    return None


def _extract_dmarc_policy(record: str | None) -> str | None:
    if not record:
        return None

    for part in record.split(";"):
        key_value = part.strip().split("=", 1)
        if len(key_value) == 2 and key_value[0].lower() == "p":
            return key_value[1].lower()

    return None


def _score_domain(mx_records: list[str], spf_record: str | None, dmarc_policy: str | None) -> int:
    score = 0

    if mx_records:
        score += 35
    if spf_record:
        score += 30
    if dmarc_policy == "none":
        score += 10
    elif dmarc_policy == "quarantine":
        score += 25
    elif dmarc_policy == "reject":
        score += 35

    return score


def _recommend(
    mx_records: list[str], spf_record: str | None, dmarc_policy: str | None
) -> list[str]:
    recommendations = []

    if not mx_records:
        recommendations.append("Add MX records so the domain can receive email.")
    if not spf_record:
        recommendations.append("Add an SPF TXT record to define authorized email senders.")
    if dmarc_policy is None:
        recommendations.append("Add a DMARC TXT record at _dmarc to protect against spoofing.")
    elif dmarc_policy == "none":
        recommendations.append("Move DMARC from p=none to quarantine or reject after monitoring.")

    return recommendations
