import os

import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    """
    Returns the application URL to test.

    The URL is read from the BASE_URL environment variable.
    If BASE_URL is not set, the local development server is used.
    """

    return os.getenv("BASE_URL", "http://127.0.0.1:5000")

@pytest.fixture(scope="session")
def sync_api_key():
    """
    Returns the Sync API key from the environment.
    """

    key = os.getenv("SYNC_API_KEY")

    assert key is not None, (
        "SYNC_API_KEY environment variable is not set."
    )

    return key

@pytest.fixture
def valid_trade_idea_payload():
    """
    Returns a valid payload for the Sync API.
    """

    return {
        "table": "trade_ideas",
        "rows": [
            {
                "ts": "2026-07-06T10:00:00Z",
                "strategy": "Bull Put Spread",
                "short_strike": 6200,
                "long_strike": 6150,
                "credit": 1.25,
                "status": "OPEN"
            }
        ]
    }

@pytest.fixture
def unknown_table_payload():
    """
    Payload with an invalid table name.
    """

    return {
        "table": "unknown_table",
        "rows": [
            {
                "id": 1
            }
        ]
    }


@pytest.fixture
def missing_table_payload():
    """
    Payload missing the table field.
    """

    return {
        "rows": [
            {
                "id": 1
            }
        ]
    }


@pytest.fixture
def empty_rows_payload():
    """
    Payload containing an empty rows array.
    """

    return {
        "table": "trade_ideas",
        "rows": []
    }

@pytest.fixture
def missing_rows_payload():
    """
    Payload missing the rows field.
    """

    return {
        "table": "trade_ideas",
    }


@pytest.fixture
def invalid_json_payload():
    """
    Payload with an invalid JSON structure.
    """

    return "this-is-not-a-json-object"


@pytest.fixture
def sql_injection_payload():
    """
    Payload containing a SQL injection attempt.
    """

    return {
        "table": "trade_ideas",
        "rows": [
            {
                "ts": "2026-07-06T10:00:00Z",
                "strategy": "'; DROP TABLE trade_ideas; --",
                "short_strike": 6200,
                "long_strike": 6150,
                "credit": 1.25,
                "status": "OPEN",
            }
        ],
    }


@pytest.fixture
def xss_payload():
    """
    Payload containing an XSS attempt.
    """

    return {
        "table": "trade_ideas",
        "rows": [
            {
                "ts": "2026-07-06T10:00:00Z",
                "strategy": "<script>alert('xss')</script>",
                "short_strike": 6200,
                "long_strike": 6150,
                "credit": 1.25,
                "status": "OPEN",
            }
        ],
    }


@pytest.fixture
def oversized_payload():
    """
    Payload larger than the application's MAX_ROWS limit.
    """

    row = {
        "ts": "2026-07-06T10:00:00Z",
        "strategy": "Bull Put Spread",
        "short_strike": 6200,
        "long_strike": 6150,
        "credit": 1.25,
        "status": "OPEN",
    }

    return {
        "table": "trade_ideas",
        "rows": [row] * 5001,
    }

@pytest.fixture(scope="module")
def health_response(base_url):
    """
    Sends a request to the health endpoint once and
    shares the response across all health tests.
    """

    return requests.get(f"{base_url}/api/health")
