import boto3
from botocore.stub import Stubber


# Create a simulated AWS S3 client.
def create_s3_client():
    return boto3.client(
        "s3",
        region_name="us-east-1",
        aws_access_key_id="testing",
        aws_secret_access_key="testing"
    )


# Simulate an AWS S3 API response.
def get_simulated_buckets():
    client = create_s3_client()

    response = {
        "Buckets": [
            {"Name": "secure-company-storage"},
            {"Name": "insecure-company-backups"},
            {"Name": "company-application-logs"}
        ]
    }

    with Stubber(client) as stubber:
        stubber.add_response("list_buckets", response, {})
        return client.list_buckets()["Buckets"]