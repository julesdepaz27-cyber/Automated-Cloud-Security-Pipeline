# Automated Cloud Security & DevSecOps Pipeline — Architecture

## Architecture Overview

This project demonstrates automated cloud security auditing, Infrastructure as Code security scanning, containerization, and continuous integration using a simulated AWS environment.

## Architecture Diagram

```mermaid
flowchart TD
    A[GitHub Repository] --> B[GitHub Actions CI/CD]
    B --> C[Pytest Automated Testing]
    B --> D[Python Security Scanner]
    B --> E[Checkov IaC Scanning]
    B --> F[Docker Build and Testing]

    G[Simulated AWS S3 Resources] --> D
    H[Simulated IAM Policies] --> D
    I[Boto3 and Botocore Stubber] --> D

    D --> J[JSON Security Report]
    J --> K[GitHub Actions Artifact]

    L[Hardened Terraform Configuration] --> E
    M[Insecure Terraform Configuration] --> E
    E --> N[Baseline Security Gate]

    F --> O[Isolated Non-Root Container]
```

## Core Components

| Component | Technology | Purpose |
|---|---|---|
| Security Scanner | Python | Detect cloud security misconfigurations |
| AWS Simulation | Boto3 and Botocore | Simulate AWS S3 API responses |
| Serverless Interface | AWS Lambda-compatible handler | Return structured audit results |
| Infrastructure as Code | Terraform | Define comparative S3 configurations |
| Security Scanning | Checkov | Identify infrastructure misconfigurations |
| Automated Testing | Pytest | Validate security auditing logic |
| Containerization | Docker | Provide an isolated execution environment |
| CI/CD Automation | GitHub Actions | Automate testing and security scanning |
| Security Reporting | JSON | Document findings and severity levels |

## Security Controls

- S3 public access protection
- S3 encryption configuration auditing
- S3 bucket versioning
- IAM unrestricted permission detection
- Non-root container execution
- Network-isolated container testing
- Restricted GitHub Actions permissions
- Automated baseline security checks

## Architecture Limitations

- AWS resources and IAM policies are simulated.
- No live AWS infrastructure is deployed.
- The Lambda-compatible handler is tested locally.
- Security findings are reported without automatic remediation.
- Terraform configurations contain documented security gaps.
- The GitHub Actions workflow requires execution verification.

## Design Objectives

- Automate repetitive cloud security assessments.
- Integrate security into the software development lifecycle.
- Identify infrastructure misconfigurations before deployment.
- Demonstrate least-privilege and defense-in-depth principles.
- Produce structured and reproducible security reports.
