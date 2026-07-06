# API Test Plan

## Objective

The objective of this test plan is to verify that all API endpoints of the GEX Sample Cloud application function correctly, securely, and consistently under normal and abnormal conditions.

The testing covers:

- Functional testing
- API validation
- Authentication testing
- Input validation
- Negative testing
- Security testing
- Performance testing (future phase)

---

## Application Endpoints

| Endpoint | Method | Authentication | Description |
|----------|--------|----------------|-------------|
| / | GET | No | Dashboard homepage |
| /api/health | GET | No | Application health endpoint |
| /healthz | GET | No | Kubernetes/Cloud health endpoint |
| /api/sync/push | POST | API Key | Synchronizes data into the database |
| /webhook/tradingview | POST | Webhook Secret | Receives TradingView webhook alerts |

---

## Test Categories

### Functional Tests

Verify that every endpoint behaves as expected.

Examples:

- Returns correct status code
- Returns expected content
- Returns expected JSON
- Handles valid requests correctly

---

### Authentication Tests

Verify protected endpoints reject unauthorized requests.

Examples:

- Missing API Key
- Invalid API Key
- Missing Webhook Secret
- Invalid Webhook Secret

---

### Input Validation

Verify invalid input is handled safely.

Examples:

- Empty JSON
- Invalid JSON
- Missing required fields
- Unknown table
- Empty rows
- Oversized payload

---

### Security Tests

Verify the application is resistant to common attacks.

Examples:

- SQL Injection
- Cross Site Scripting (XSS)
- Path Traversal
- Command Injection
- Secret Leakage

---

### Performance Tests (Future Phase)

Verify application performance under load.

Examples:

- Response Time
- Concurrent Users
- Stress Testing
- Load Testing
- Spike Testing

---

## Success Criteria

The API test suite is considered successful when:

- Every endpoint passes functional tests.
- Authentication is enforced correctly.
- Invalid input returns appropriate error responses.
- No request causes an unexpected server error.
- Protected endpoints do not expose sensitive information.
