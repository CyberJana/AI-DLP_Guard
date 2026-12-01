from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_scan_returns_masked_findings_and_unicode_offsets():
    text = "🔒 test@example.com ABCDE1234F ABCD0123456 4111 1111 1111 1111"
    response = client.post("/api/v1/scans/text", json={"text": text})
    assert response.status_code == 200
    findings = response.json()["findings"]
    assert [f["category"] for f in findings] == ["email", "pan", "ifsc", "payment_card"]
    assert [text[f["start"]:f["end"]] for f in findings] == [
        "test@example.com", "ABCDE1234F", "ABCD0123456", "4111 1111 1111 1111"
    ]
    assert all(f["masked"] == "[REDACTED]" for f in findings)
    assert text not in response.text


def test_invalid_card_and_unrelated_text_are_not_detected():
    response = client.post("/api/v1/scans/text", json={"text": "No secrets. 4111 1111 1111 1112"})
    assert response.json() == {"findings": []}


def test_digits_inside_alphanumeric_identifiers_do_not_consume_card():
    response = client.post("/api/v1/scans/text", json={"text": "ABCD0123456 4111 1111 1111 1111"})
    assert [f["category"] for f in response.json()["findings"]] == ["ifsc", "payment_card"]


def test_rejects_empty_oversized_and_unexpected_inputs():
    for payload in ({"text": ""}, {"text": "a" * 100_001}, {"text": 12}, {"text": "x", "extra": True}):
        assert client.post("/api/v1/scans/text", json=payload).status_code == 422


def test_validation_error_does_not_echo_input():
    response = client.post("/api/v1/scans/text", json={"text": "private text", "extra": True})
    assert response.status_code == 422
    assert "private text" not in response.text


def test_health():
    assert client.get("/api/v1/health").json() == {"status": "ok"}
