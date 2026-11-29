# Intentionally incomplete S3 configuration.
# For local security scanning only.
# DO NOT DEPLOY.

resource "aws_s3_bucket" "insecure_storage" {
  bucket = "portfolio-insecure-storage-example"

  tags = {
    Name        = "Insecure Storage"
    Environment = "Testing"
  }
}