import json
from pathlib import Path
from aws_simulation import get_simulated_buckets

# Locate the simulated AWS resources.
BASE_DIR = Path(__file__).resolve().parent.parent
RESOURCE_DIR = BASE_DIR / "simulated-resources"


# Load simulated resource configurations.
def load_resources(filename):
    with open(RESOURCE_DIR / filename, encoding="utf-8") as file:
        return json.load(file)


# Audit S3 bucket security configurations.
def audit_s3_buckets(buckets):
    findings = []

    controls = {
        "public_access_blocked": (
            "Public access protections disabled", "HIGH"
        ),
        "encryption_enabled": (
            "Encryption disabled in simulated configuration", "HIGH"
        ),
        "versioning_enabled": (
            "Bucket versioning disabled", "MEDIUM"
        )
    }

    for bucket in buckets:
        for control, (issue, severity) in controls.items():
            if not bucket.get(control, False):
                findings.append({
                    "service": "S3",
                    "resource": bucket["bucket_name"],
                    "severity": severity,
                    "issue": issue
                })

    return findings

    # Audit IAM policies for excessive permissions.
def audit_iam_policies(policies):
    findings = []

    for policy in policies:
        for statement in policy.get("Statement", []):
            if statement.get("Effect") != "Allow":
                continue

            actions = statement.get("Action", [])

            if isinstance(actions, str):
                actions = [actions]

            if "*" in actions:
                findings.append({
                    "service": "IAM",
                    "resource": policy["policy_name"],
                    "severity": "CRITICAL",
                    "issue": "Unrestricted IAM action permissions"
                })

    return findings

# Run the complete cloud security audit.
def run_audit():
    discovered_buckets = get_simulated_buckets()
    bucket_names = {bucket["Name"] for bucket in discovered_buckets}

    buckets = [
        bucket
        for bucket in load_resources("s3-buckets.json")
        if bucket["bucket_name"] in bucket_names
    ]

    policies = load_resources("iam-policies.json")

    findings = audit_s3_buckets(buckets)
    findings.extend(audit_iam_policies(policies))

    report = {
        "environment": "Simulated AWS Environment",
        "resources_scanned": len(buckets) + len(policies),
        "total_findings": len(findings),
        "severity_summary": {
            "CRITICAL": sum(f["severity"] == "CRITICAL" for f in findings),
            "HIGH": sum(f["severity"] == "HIGH" for f in findings),
            "MEDIUM": sum(f["severity"] == "MEDIUM" for f in findings)
        },
        "findings": findings
    }

    return report


# Generate and save the security report.
if __name__ == "__main__":
    report = run_audit()

    report_path = BASE_DIR / "reports" / "security-report.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(json.dumps(report, indent=4))
    print("\nSecurity audit completed successfully.")
    print(f"Report saved to: {report_path}")