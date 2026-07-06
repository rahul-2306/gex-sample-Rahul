import requests


def test_sync_requires_api_key(
    base_url,
    valid_trade_idea_payload
):
    """
    Verify the Sync API rejects requests without an API key.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        json=valid_trade_idea_payload
    )

    assert response.status_code == 401

    data = response.json()

    assert data["error"] == "unauthorized"


def test_sync_accepts_valid_api_key(
    base_url,
    sync_api_key,
    valid_trade_idea_payload
):
    """
    Verify the Sync API accepts a valid API key.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={
            "X-Sync-Key": sync_api_key
        },
        json=valid_trade_idea_payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"

    assert data["applied"] == 1


def test_sync_rejects_invalid_api_key(
    base_url,
    valid_trade_idea_payload
):
    """
    Verify the Sync API rejects an invalid API key.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={
            "X-Sync-Key": "this-is-an-invalid-api-key"
        },
        json=valid_trade_idea_payload
    )

    assert response.status_code == 401

    data = response.json()

    assert data["error"] == "unauthorized"


def test_sync_rejects_unknown_table(
    base_url,
    sync_api_key,
    unknown_table_payload
):
    """
    Verify the Sync API rejects an unknown table.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=unknown_table_payload,
    )

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "unknown_table"


def test_sync_rejects_missing_table(
    base_url,
    sync_api_key,
    missing_table_payload
):
    """
    Verify the Sync API rejects requests with no table field.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=missing_table_payload,
    )

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "unknown_table"


def test_sync_rejects_empty_rows(
    base_url,
    sync_api_key,
    empty_rows_payload
):
    """
    Verify the Sync API rejects an empty rows list.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=empty_rows_payload,
    )

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "no_rows"


def test_sync_rejects_missing_rows(
    base_url,
    sync_api_key
):
    """
    Verify the Sync API rejects requests with no rows field.
    """

    payload = {
        "table": "trade_ideas",
    }

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=payload,
    )

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "no_rows"

# ============================================================================
# Payload Validation Tests
# ============================================================================

def test_sync_rejects_empty_api_key(
    base_url,
    valid_trade_idea_payload,
):
    """
    Verify an empty API key is rejected.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": ""},
        json=valid_trade_idea_payload,
    )

    assert response.status_code == 401
    assert response.json()["error"] == "unauthorized"


def test_sync_rejects_invalid_json(
    base_url,
    sync_api_key,
    invalid_json_payload,
):
    """
    Verify invalid JSON is rejected.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={
            "X-Sync-Key": sync_api_key,
            "Content-Type": "application/json",
        },
        data=invalid_json_payload,
    )

    assert response.status_code == 400
    assert response.json()["error"] == "invalid_payload"


def test_sync_rejects_oversized_payload(
    base_url,
    sync_api_key,
    oversized_payload,
):
    """
    Verify payloads larger than MAX_ROWS are rejected.
    """

    response = requests.post(
        f"{base_url}/api/sync/push",
        headers={"X-Sync-Key": sync_api_key},
        json=oversized_payload,
    )

    assert response.status_code == 413
    assert response.json()["error"] == "too_many_rows"
