import requests


def test_dashboard_returns_200(base_url):
    """
    Verify dashboard returns HTTP 200.
    """

    response = requests.get(f"{base_url}/")

    assert response.status_code == 200


def test_dashboard_returns_html(base_url):
    """
    Verify dashboard returns HTML.
    """

    response = requests.get(f"{base_url}/")

    assert "text/html" in response.headers["Content-Type"]


def test_dashboard_contains_title(base_url):
    """
    Verify dashboard page has HTML.
    """

    response = requests.get(f"{base_url}/")

    assert "<html" in response.text.lower()


def test_dashboard_contains_table(base_url):
    """
    Verify dashboard renders a table.
    """

    response = requests.get(f"{base_url}/")

    assert "<table" in response.text.lower()


def test_dashboard_not_empty(base_url):
    """
    Dashboard should not be empty.
    """

    response = requests.get(f"{base_url}/")

    assert len(response.text) > 100


def test_dashboard_response_time(base_url):
    """
    Dashboard should respond quickly.
    """

    response = requests.get(f"{base_url}/")

    assert response.elapsed.total_seconds() < 2


def test_dashboard_disallows_post(base_url):
    """
    Dashboard must reject POST.
    """

    response = requests.post(f"{base_url}/")

    assert response.status_code in (403, 405)


def test_dashboard_has_security_headers(base_url):
    """
    Dashboard should return security headers.
    """

    response = requests.get(f"{base_url}/")

    assert "X-Frame-Options" in response.headers
    assert "Content-Security-Policy" in response.headers
    assert "X-Content-Type-Options" in response.headers
