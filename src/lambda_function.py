import json
from security_audit import run_audit


# AWS Lambda-compatible security audit handler.
def lambda_handler(event, context):
    report = run_audit()

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(report)
    }