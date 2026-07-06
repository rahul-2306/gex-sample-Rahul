import requests


def check_endpoint(name, url):
    try:
        r = requests.get(url, timeout=10)

        return {
            "name": name,
            "status": "PASS" if r.status_code == 200 else "FAIL",
            "status_code": r.status_code,
            "response_time_ms": round(r.elapsed.total_seconds() * 1000, 2),
        }

    except Exception as e:
        return {
            "name": name,
            "status": "FAIL",
            "error": str(e),
        }


def run_functional_tests(
    base_url,
    api_key=None,
    webhook_secret=None,
):
    tests = []

    endpoints = [
        ("Dashboard", "/"),
        ("Health", "/api/health"),
        ("GEX Latest", "/api/gex/latest"),
        ("Trade Ideas", "/api/trade-ideas"),
    ]

    for name, endpoint in endpoints:
        tests.append(
            check_endpoint(
                name,
                f"{base_url}{endpoint}",
            )
        )

    return tests
