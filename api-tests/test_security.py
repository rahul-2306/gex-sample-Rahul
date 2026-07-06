import requests


# ============================================================
# SQL Injection Tests
# ============================================================

def test_sql_injection_payload_is_treated_as_data(
    base_url,
    sync_api_key,
    sql_injection_payload,
):
    """
    SQL injection strings should not execute.
    They should be stored as ordinary text.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=sql_injection_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"

    assert data["applied"] == 1


# ============================================================
# XSS Tests
# ============================================================

def test_xss_payload_is_treated_as_data(
    base_url,
    sync_api_key,
    xss_payload,
):
    """
    HTML/JS payloads should be treated as plain text.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=xss_payload,
    )

    assert response.status_code == 200

    assert response.json()["status"] == "ok"


# ============================================================
# HTTP Method Validation
# ============================================================

def test_sync_rejects_get(base_url):
    response = requests.get(f"{base_url}/api/sync/push")

    assert response.status_code in (403, 405)


def test_sync_rejects_put(base_url):
    response = requests.put(f"{base_url}/api/sync/push")

    assert response.status_code in (403, 405)


def test_sync_rejects_delete(base_url):
    response = requests.delete(f"{base_url}/api/sync/push")

    assert response.status_code in (403, 405)


# ============================================================
# Security Headers
# ============================================================

def test_sync_contains_security_headers(base_url):
    response = requests.get(f"{base_url}/api/health")

    headers = response.headers

    assert "Content-Security-Policy" in headers
    assert "Strict-Transport-Security" in headers
    assert "X-Frame-Options" in headers
    assert "X-Content-Type-Options" in headers
    assert "Permissions-Policy" in headers
