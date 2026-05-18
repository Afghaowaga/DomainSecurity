import pytest

from app.services.domain_email_security import (
    _extract_dmarc_policy,
    _normalize_domain,
    _recommend,
    _score_domain,
)


@pytest.mark.parametrize(
    ("input_domain", "expected"),
    [
        ("example.com", "example.com"),
        ("EXAMPLE.com", "example.com"),
        ("https://example.com/path", "example.com"),
        ("http://www.example.com/", "www.example.com"),
    ],
)
def test_normalize_domain_accepts_domains_and_urls(input_domain, expected):
    assert _normalize_domain(input_domain) == expected


@pytest.mark.parametrize(
    "input_domain",
    ["localhost", "not a domain", "https://", "-example.com", "example"],
)
def test_normalize_domain_rejects_invalid_domains(input_domain):
    with pytest.raises(ValueError):
        _normalize_domain(input_domain)


@pytest.mark.parametrize(
    ("record", "expected"),
    [
        ("v=DMARC1; p=reject; rua=mailto:test@example.com", "reject"),
        ("v=DMARC1;p=quarantine", "quarantine"),
        ("v=DMARC1; p=none", "none"),
        (None, None),
    ],
)
def test_extract_dmarc_policy(record, expected):
    assert _extract_dmarc_policy(record) == expected


def test_score_domain_maxes_at_one_hundred():
    assert _score_domain(["10 mail.example.com."], "v=spf1 include:_spf.example.com ~all", "reject") == 100


def test_recommendations_for_missing_records():
    assert _recommend([], None, None) == [
        "Add MX records so the domain can receive email.",
        "Add an SPF TXT record to define authorized email senders.",
        "Add a DMARC TXT record at _dmarc to protect against spoofing.",
    ]

