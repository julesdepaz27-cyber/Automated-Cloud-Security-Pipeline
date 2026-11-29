# ☁️ Automated Cloud Security & DevSecOps Pipeline

## 📌 Project Overview

An automated cloud security auditing and DevSecOps pipeline designed to identify cloud infrastructure misconfigurations, excessive IAM permissions, and security compliance gaps within a simulated AWS environment.

This project demonstrates cloud security automation, Infrastructure as Code security, containerization, automated testing, and CI/CD integration.

## 🛠️ Technologies Used

- Python
- AWS S3
- AWS IAM
- AWS Lambda-compatible functions
- Boto3
- Botocore Stubber
- Terraform (HCL)
- Checkov
- Docker
- GitHub Actions
- Pytest
- JSON
- Git and GitHub

## 🔐 Key Features

- Automated S3 security configuration auditing
- Detection of unrestricted IAM action permissions
- Simulated AWS API interactions using Boto3
- Security finding severity classification
- Automated JSON security report generation
- Lambda-compatible security auditing
- Infrastructure as Code security scanning
- Automated baseline security enforcement
- Non-root Docker container execution
- Network-isolated container testing
- Continuous integration through GitHub Actions

## 📐 Architecture

View the complete [Architecture Documentation](architecture.md).

## 📊 Security Audit Results

| Metric | Result |
|---|---:|
| Resources scanned | 6 |
| Total security findings | 5 |
| Critical findings | 1 |
| High findings | 2 |
| Medium findings | 2 |
| Automated tests passed locally | 9/9 |

## 🚨 Identified Security Findings

| Security Finding | Severity |
|---|---|
| Unrestricted IAM action permissions | Critical |
| S3 public access protections disabled | High |
| S3 encryption disabled in simulated configuration | High |
| Backup bucket versioning disabled | Medium |
| Application log bucket versioning disabled | Medium |

## 🛡️ Infrastructure Security Scanning

Checkov was used to evaluate two Terraform configurations.

| Configuration | Passed | Failed | Pass Rate |
|---|---:|---:|---:|
| Hardened infrastructure | 10 | 5 | 66.67% |
| Insecure infrastructure | 4 | 7 | 36.36% |

The hardened configuration includes explicit public access protections, server-side encryption, and bucket versioning.

The configurations generate different numbers of checks because they contain different Terraform resources.

### Remaining Security Improvements

- S3 lifecycle configuration
- S3 event notifications
- S3 access logging
- Cross-region replication
- AWS KMS-based encryption

## ⚙️ CI/CD Security Pipeline

The GitHub Actions workflow is configured to:

1. Install application dependencies.
2. Execute automated Pytest tests.
3. Run the cloud security scanner.
4. Upload the JSON security report.
5. Scan Terraform configurations using Checkov.
6. Enforce selected baseline security controls.
7. Build the Docker image.
8. Test the container without external network access.

The full comparison scans are report-only, while selected baseline controls are enforced through a security gate.

## 🐳 Docker Security

The container implements:

- Lightweight Python base image
- Non-root application user
- Restricted build context
- Minimal application dependencies
- Network-isolated execution

## 💻 Running the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Security Scanner

```bash
python src/security_audit.py
```

### Run Automated Tests

```bash
python -m pytest tests -v
```

### Scan Terraform Infrastructure

```bash
python -m checkov.main -d terraform/secure --framework terraform --compact
```

### Build the Docker Image

```bash
docker build -t cloud-security-scanner:1.0 .
```

### Run the Docker Container

```bash
docker run --rm --network none cloud-security-scanner:1.0
```

## 📁 Project Structure

```text
automated-cloud-security-pipeline/
├── .github/
│   └── workflows/
│       └── security-pipeline.yml
├── src/
│   ├── security_audit.py
│   ├── aws_simulation.py
│   └── lambda_function.py
├── tests/
│   └── test_security_audit.py
├── simulated-resources/
│   ├── s3-buckets.json
│   └── iam-policies.json
├── terraform/
│   ├── secure/
│   │   └── main.tf
│   └── insecure/
│       └── main.tf
├── reports/
│   └── security-report.json
├── architecture.md
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## 🎯 Skills Demonstrated

- Cloud Security Engineering
- Security Automation
- DevSecOps
- CI/CD Security
- Infrastructure as Code
- Identity and Access Management
- Container Security
- Security Risk Assessment
- Automated Software Testing
- Security Reporting

## ⚠️ Project Scope and Limitations

This project was developed for educational and professional portfolio purposes.

AWS resources are simulated, and no live cloud infrastructure is deployed. The Lambda-compatible handler is tested locally. Security findings are reported without automatic remediation.

The Terraform configurations are intended for local security scanning and should not be deployed as-is.

The GitHub Actions CI/CD pipeline was successfully executed in 47 seconds, completing automated testing, simulated cloud security auditing, infrastructure scanning, baseline security enforcement, and Docker container validation.

## 👩‍💻 Author

**Juliet DePaz**

Aspiring Cloud Security Engineer

[GitHub Profile](https://github.com/julesdepaz27-cyber)

---

Built to demonstrate practical cloud security engineering, security automation, and DevSecOps skills.
