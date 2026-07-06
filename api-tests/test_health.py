def test_health_returns_200(health_response):
    """Verify the health endpoint returns HTTP 200."""

    assert health_response.status_code == 200


def test_health_returns_json(health_response):
    """Verify the response is JSON."""

    assert health_response.headers["Content-Type"].startswith("application/json")


def test_health_contains_status_field(health_response):
    """Verify the response contains the status field."""

    data = health_response.json()

    assert "status" in data


def test_health_contains_db_ok_field(health_response):
    """Verify the response contains the db_ok field."""

    data = health_response.json()

    assert "db_ok" in data


def test_health_status_value(health_response):
    """Verify status is either ok or degraded."""

    data = health_response.json()

    assert data["status"] in ["ok", "degraded"]


def test_health_db_ok_is_boolean(health_response):
    """Verify db_ok is a boolean."""

    data = health_response.json()

    assert isinstance(data["db_ok"], bool)

def test_health_response_time(health_response):
    """
    Verify the health endpoint responds quickly.
    """

    response_time = health_response.elapsed.total_seconds()

    assert response_time < 1
