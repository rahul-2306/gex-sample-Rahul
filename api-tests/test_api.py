import requests


# ============================================================
# GEX API Tests
# ============================================================

def test_gex_latest_returns_200(base_url):
    response = requests.get(f"{base_url}/api/gex/latest")
    assert response.status_code == 200


def test_gex_latest_returns_json(base_url):
    response = requests.get(f"{base_url}/api/gex/latest")
    assert response.headers["Content-Type"].startswith("application/json")


def test_gex_latest_returns_list(base_url):
    response = requests.get(f"{base_url}/api/gex/latest")
    data = response.json()
    assert isinstance(data, list)


def test_gex_latest_response_time(base_url):
    response = requests.get(f"{base_url}/api/gex/latest")
    assert response.elapsed.total_seconds() < 2


def test_gex_latest_disallows_post(base_url):
    response = requests.post(f"{base_url}/api/gex/latest")
    assert response.status_code in (403, 405)


# ============================================================
# Trade Ideas API Tests
# ============================================================

def test_trade_ideas_returns_200(base_url):
    response = requests.get(f"{base_url}/api/trade-ideas")
    assert response.status_code == 200


def test_trade_ideas_returns_json(base_url):
    response = requests.get(f"{base_url}/api/trade-ideas")
    assert response.headers["Content-Type"].startswith("application/json")


def test_trade_ideas_returns_list(base_url):
    response = requests.get(f"{base_url}/api/trade-ideas")
    data = response.json()
    assert isinstance(data, list)


def test_trade_ideas_response_time(base_url):
    response = requests.get(f"{base_url}/api/trade-ideas")
    assert response.elapsed.total_seconds() < 2


def test_trade_ideas_disallows_post(base_url):
    response = requests.post(f"{base_url}/api/trade-ideas")
    assert response.status_code in (403, 405)


# ============================================================
# Query Parameter Tests
# ============================================================

def test_trade_ideas_status_filter_open(base_url):
    response = requests.get(
        f"{base_url}/api/trade-ideas",
        params={"status": "OPEN"},
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_trade_ideas_unknown_status(base_url):
    response = requests.get(
        f"{base_url}/api/trade-ideas",
        params={"status": "DOES_NOT_EXIST"},
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ============================================================
# Security Header Tests
# ============================================================

def test_api_has_security_headers(base_url):
    response = requests.get(f"{base_url}/api/gex/latest")

    assert "X-Frame-Options" in response.headers
    assert "X-Content-Type-Options" in response.headers
    assert "Content-Security-Policy" in response.headers
