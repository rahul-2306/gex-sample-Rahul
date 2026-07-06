import requests


SQL_PAYLOADS = [
    "' OR 1=1 --",
    "'; DROP TABLE trade_ideas; --",
    "' UNION SELECT NULL,NULL --",
    "admin'--",
]


XSS_PAYLOADS = [
    "<script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    "<svg/onload=alert(1)>",
]


def run_security_tests(
    base_url,
    api_key=None,
    webhook_secret=None,
):

    results = []

    headers = {}

    if api_key:
        headers["X-Sync-Key"] = api_key

    for payload in SQL_PAYLOADS:

        response = requests.post(
            f"{base_url}/api/sync/push",
            headers=headers,
            json={
                "table": "trade_ideas",
                "rows": [
                    {
                        "ts": "2026",
                        "strategy": payload,
                        "short_strike": 1,
                        "long_strike": 2,
                        "credit": 1,
                        "status": "OPEN",
                    }
                ],
            },
            timeout=10,
        )

        results.append(
            {
                "type": "SQL Injection",
                "payload": payload,
                "status": "PASS"
                if response.status_code != 500
                else "FAIL",
                "status_code": response.status_code,
            }
        )

    for payload in XSS_PAYLOADS:

        response = requests.post(
            f"{base_url}/api/sync/push",
            headers=headers,
            json={
                "table": "trade_ideas",
                "rows": [
                    {
                        "ts": "2026",
                        "strategy": payload,
                        "short_strike": 1,
                        "long_strike": 2,
                        "credit": 1,
                        "status": "OPEN",
                    }
                ],
            },
            timeout=10,
        )

        results.append(
            {
                "type": "XSS",
                "payload": payload,
                "status": "PASS"
                if response.status_code != 500
                else "FAIL",
                "status_code": response.status_code,
            }
        )

    response = requests.get(
        f"{base_url}/api/health",
        timeout=10,
    )

    required_headers = [
        "Content-Security-Policy",
        "Strict-Transport-Security",
        "X-Content-Type-Options",
        "X-Frame-Options",
        "Referrer-Policy",
        "Permissions-Policy",
    ]

    for header in required_headers:

        results.append(
            {
                "type": "Security Header",
                "payload": header,
                "status": "PASS"
                if header in response.headers
                else "FAIL",
            }
        )

    return results
