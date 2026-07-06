# Secure Cloud Migration of the GEX Sample Service

## Executive Summary

This project demonstrates the secure containerization and deployment of the GEX Sample Service to Google Cloud. The application was packaged using Docker, deployed to Google Cloud Run, and configured according to cloud security best practices.

The deployment uses Google Secret Manager to securely provide application secrets at runtime, a dedicated least-privilege runtime service account, HTTPS-only access through Google Cloud Run, and an automated deployment pipeline implemented with Google Cloud Build. The solution follows cloud security best practices by separating runtime permissions from build permissions and by keeping all application secrets outside of the source code and container image.

The deployed application successfully passed all 14 security validation tests provided by the QA team. The deployment was also successfully automated using Google Cloud Build, providing a reproducible build and deployment process while meeting the security requirements defined in `SECURITY_TESTS.md`.



## Solution Architecture

The application is deployed as a containerized Flask service on Google Cloud Run. The deployment follows a serverless architecture that minimizes operational overhead while implementing security best practices such as least-privilege access, managed secrets, HTTPS-only communication, and automated deployments.

### Architecture Components

| Component | Purpose |
|-----------|---------|
| Docker | Packages the Flask application into a portable container image. |
| Gunicorn | Production WSGI server used to run the Flask application. |
| Artifact Registry | Stores versioned Docker container images securely. |
| Google Cloud Build | Automates image build, push, and Cloud Run deployment. |
| Google Cloud Run | Hosts the application as a fully managed serverless container service. |
| Secret Manager | Stores application secrets securely and injects them at runtime. |
| IAM Service Account | Provides least-privilege access for the running application. |

### Deployment Workflow

1. The application source code is packaged into a Docker image.
2. Cloud Build builds the image.
3. The image is pushed to Artifact Registry.
4. Cloud Build deploys the latest image to Cloud Run.
5. Cloud Run injects secrets from Secret Manager during startup.
6. The application starts using Gunicorn and serves HTTPS traffic.

This architecture separates application code, container images, secrets, and runtime permissions, reducing operational risk and improving security.

## Containerization

The application was containerized using Docker with a lightweight `python:3.9-slim` base image. The image installs only the required production dependencies, copies the application source code, creates a dedicated non-root user, and starts the application using Gunicorn.

### Container Security

The Docker image follows several production best practices:

- Uses a minimal Python base image.
- Runs the application as a non-root user.
- Uses Gunicorn instead of the Flask development server.
- Reads configuration from environment variables.
- Does not include secrets inside the container image.
- Uses Cloud Run's provided `PORT` environment variable.

## Deployment Automation

Deployment is fully automated using Google Cloud Build.

The build pipeline performs the following actions:

1. Builds the Docker image.
2. Pushes the image to Artifact Registry.
3. Deploys the latest image to Google Cloud Run.
4. Configures runtime environment variables.
5. Injects secrets from Secret Manager.
6. Uses the dedicated runtime service account.

The deployment pipeline is defined in `cloudbuild.yaml`, allowing the entire deployment process to be reproduced using a single command:

```bash
gcloud builds submit --config cloudbuild.yaml
```

The Cloud Build pipeline was successfully executed, automatically building the Docker image, pushing it to Artifact Registry, and deploying the latest revision to Google Cloud Run. This provides a consistent and reproducible deployment process.

## Secret Management

Application secrets are managed using Google Secret Manager instead of being stored in source code, Docker images, or configuration files.

The following secrets were created and injected into the Cloud Run service during deployment:

| Secret | Purpose |
|---------|---------|
| `SYNC_API_KEY` | Authenticates requests to the synchronization endpoint. |
| `FLASK_SECRET_KEY` | Used by Flask for session and application security. |
| `WEBHOOK_SECRET` | Authenticates TradingView webhook requests. |

Secrets are injected into the running container using the Cloud Run `--set-secrets` option during deployment. As a result:

- No secrets are committed to the Git repository.
- No secrets are embedded inside the Docker image.
- Development default secrets are replaced with strong production secrets.
- Secret rotation can be performed without rebuilding the container image.

## Least-Privilege IAM

A dedicated runtime service account was created for the Cloud Run service.

**Runtime Service Account**

`gex-runtime-sa@gex-sample-rahul.iam.gserviceaccount.com`

The runtime service account was granted only the permissions required by the application.

| IAM Role | Reason |
|----------|--------|
| Secret Manager Secret Accessor | Allows Cloud Run to retrieve application secrets at startup. |

No Owner, Editor, or other broad project-level roles were assigned to the runtime service account.

The Cloud Build execution account was granted only the permissions required to build container images, push them to Artifact Registry, and deploy Cloud Run services. Runtime permissions remain isolated from build permissions.

## Security Validation

The deployed application was validated against the provided QA security test suite (`gex-sample-cloud-tests`). All security checks completed successfully.

### Security Test Results

| Validation | Status |
|------------|--------|
| HTTPS Only | ✅ Passed |
| Security Headers | ✅ Passed |
| No Framework Banner | ✅ Passed |
| Flask Debug Disabled | ✅ Passed |
| Sync API Authentication | ✅ Passed |
| Default Development API Key Rejected | ✅ Passed |
| Webhook Authentication | ✅ Passed |
| Default Webhook Secret Rejected | ✅ Passed |
| Read-Only Public Endpoints | ✅ Passed |
| Injection Safety | ✅ Passed |
| No Exposed Configuration Files | ✅ Passed |
| Secure CORS Configuration | ✅ Passed |
| No Secret or Debug Information Leakage | ✅ Passed |
| Rate Limiting | ✅ Passed |

**Overall Result:** **14 / 14 Security Tests Passed**

### Manual Verification

The following commands were executed to validate the deployed service:

```bash
curl -I https://gex-sample-cloud-972892691668.us-central1.run.app
```

Verified security headers:

- Strict-Transport-Security
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy

The deployment also confirmed:

- Default development API keys are rejected.
- Default webhook secrets are rejected.
- Unauthorized write requests return HTTP 401.
- Non-authorized write operations return HTTP 403.

## Deployment Information

### Live Service URL

https://gex-sample-cloud-972892691668.us-central1.run.app

The application is successfully deployed and publicly accessible through Google Cloud Run over HTTPS. The deployment uses the latest container image stored in Artifact Registry and is configured to retrieve application secrets securely from Google Secret Manager during startup.

### Deployment Configuration

| Setting | Value |
|----------|-------|
| Platform | Google Cloud Run |
| Region | us-central1 |
| Container Registry | Artifact Registry |
| Artifact Repository | gex-sample-repo |
| CPU | 1 vCPU |
| Memory | 512 MiB |
| Minimum Instances | 0 |
| Maximum Instances | 2 |
| Authentication | Public (Dashboard) |
| Runtime Service Account | gex-runtime-sa@gex-sample-rahul.iam.gserviceaccount.com |

## Deployment Screenshots

### Live Application Dashboard

The application is successfully deployed on Google Cloud Run and serves the public read-only dashboard over HTTPS.

![Live Dashboard](screenshots/dashboard.png)

### Health Endpoint

The `/api/health` endpoint confirms that the application and database are healthy.

![Health Endpoint](screenshots/health-check.png)

### Security Validation

The application successfully passed all 14 automated security tests.

![Security Tests](screenshots/security-tests.png)

## Challenges and Resolutions

During implementation, several deployment and infrastructure challenges were encountered and resolved:

- Configured Docker to build Linux AMD64 images compatible with Cloud Run.
- Replaced development secrets with production secrets stored in Secret Manager.
- Configured Artifact Registry authentication for Docker.
- Implemented a dedicated least-privilege runtime service account.
- Resolved Cloud Build IAM permission issues by granting only the required roles for Storage, Artifact Registry, Cloud Run deployment, and logging.
- Validated the deployment using both manual verification and the provided QA security test suite.

## Additional Security Validation and Testing

Beyond the required QA security validation, the project was extended with additional automated testing and security verification to improve confidence in the deployment.

### Automated API Testing

An API test suite was created using **Pytest** and **Requests** to validate the deployed Cloud Run service.

The automated tests verify:

- Health endpoint availability
- Dashboard accessibility
- GEX API endpoint
- Trade Ideas API endpoint
- Synchronization endpoint authentication
- Invalid authentication handling
- Invalid request validation
- Security header verification
- Error handling
- Response time validation

A total of **44 automated API tests** were executed successfully against the deployed Cloud Run service.

### Interactive Cloud API Security Tester

The repository also includes a lightweight Cloud API Security Tester located under the `scanner/` directory.

The scanner provides a browser-based interface for validating a deployed Cloud Run application.

The scanner performs:

- Functional endpoint validation
- Authentication validation
- SQL Injection testing
- XSS payload validation
- Security header verification
- Basic performance benchmarking

The scanner accepts a Cloud Run URL together with optional authentication credentials and generates a summarized security report.

### Performance Testing

Additional performance validation was performed using:

- Pytest response-time validation
- k6 smoke testing
- k6 load testing
- k6 stress testing
- k6 spike testing
- Locust concurrent user testing

These tests provide additional confidence that the deployed service remains responsive while maintaining the required security controls.


## Future Improvements

The current solution satisfies all assignment requirements. Additional production enhancements could include:

- Cloud Armor for edge rate limiting and web application firewall (WAF) protection.
- CI/CD triggers that automatically deploy on commits to the main branch.
- Log-based monitoring and alerting using Cloud Logging.
- Vulnerability scanning for container images.
- Custom domain configuration with managed SSL certificates.
- Cloud Monitoring dashboards for application health and performance.

## Technologies Used

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.9 |
| Web Framework | Flask |
| WSGI Server | Gunicorn |
| Containerization | Docker |
| Container Registry | Google Artifact Registry |
| Build Automation | Google Cloud Build |
| Compute Platform | Google Cloud Run |
| Secret Management | Google Secret Manager |
| Identity & Access | Google Cloud IAM |
| Testing | Pytest |

## Conclusion

The GEX Sample Service was successfully containerized, securely deployed to Google Cloud Run, and automated using Google Cloud Build.

Secrets are managed through Google Secret Manager, runtime permissions follow the principle of least privilege, and the deployment satisfies all required security controls.

The deployed application successfully passed all 14 security validation tests, demonstrating compliance with the security requirements defined for this assignment.


