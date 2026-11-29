import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from security_audit import (
    run_audit,
    audit_s3_buckets,
    audit_iam_policies
)


def test_resources_scanned():
    report = run_audit()
    assert report["resources_scanned"] == 6


def test_total_findings():
    report = run_audit()
    assert report["total_findings"] == 5


def test_critical_findings():
    report = run_audit()
    assert report["severity_summary"]["CRITICAL"] == 1


def test_high_findings():
    report = run_audit()
    assert report["severity_summary"]["HIGH"] == 2


def test_medium_findings():
    report = run_audit()
    assert report["severity_summary"]["MEDIUM"] == 2

    from security_audit import audit_s3_buckets, audit_iam_policies


def test_secure_s3_bucket():
    buckets = [{
        "bucket_name": "secure-test-bucket",
        "public_access_blocked": True,
        "encryption_enabled": True,
        "versioning_enabled": True
    }]

    assert audit_s3_buckets(buckets) == []


def test_insecure_s3_bucket():
    buckets = [{
        "bucket_name": "insecure-test-bucket",
        "public_access_blocked": False,
        "encryption_enabled": False,
        "versioning_enabled": False
    }]

    assert len(audit_s3_buckets(buckets)) == 3


def test_restricted_iam_policy():
    policies = [{
        "policy_name": "ReadOnlyPolicy",
        "Statement": [{
            "Effect": "Allow",
            "Action": ["s3:GetObject"],
            "Resource": "arn:aws:s3:::test-bucket/*"
        }]
    }]

    assert audit_iam_policies(policies) == []


def test_unrestricted_iam_policy():
    policies = [{
        "policy_name": "UnrestrictedPolicy",
        "Statement": [{
            "Effect": "Allow",
            "Action": "*",
            "Resource": "*"
        }]
    }]

    findings = audit_iam_policies(policies)

    assert len(findings) == 1
    assert findings[0]["severity"] == "CRITICAL"