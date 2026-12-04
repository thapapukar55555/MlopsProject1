"""Restore an existing trained model to the project's local S3 endpoint."""

import argparse
from pathlib import Path
from urllib.parse import urlparse

from botocore.exceptions import ClientError

from src.configuration.aws_connection import S3Client
from src.entity.config_entity import ModelPusherConfig


def restore_model(model_path: Path) -> None:
    if not model_path.is_file():
        raise FileNotFoundError(f"Trained model not found: {model_path}")

    client = S3Client().s3_client
    endpoint = client.meta.endpoint_url
    if urlparse(endpoint).hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError(
            "Recovery requires a local endpoint. Set AWS_ENDPOINT_URL in .env "
            "to http://localhost:4566."
        )

    config = ModelPusherConfig()
    bucket = config.bucket_name
    key = config.s3_model_key_path
    try:
        client.head_bucket(Bucket=bucket)
    except ClientError as error:
        if error.response["Error"]["Code"] not in {"404", "NoSuchBucket", "NotFound"}:
            raise
        options = {"Bucket": bucket}
        region = client.meta.region_name
        if region != "us-east-1":
            options["CreateBucketConfiguration"] = {"LocationConstraint": region}
        client.create_bucket(**options)
        print(f"Created bucket {bucket} at {endpoint}")

    try:
        client.head_object(Bucket=bucket, Key=key)
    except ClientError as error:
        if error.response["Error"]["Code"] not in {"404", "NoSuchKey", "NotFound"}:
            raise
    else:
        print(f"Model already exists: s3://{bucket}/{key}; kept the existing model.")
        return

    client.upload_file(str(model_path), bucket, key)
    print(f"Restored {model_path} to s3://{bucket}/{key} at {endpoint}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_path", type=Path, help="Path to an existing trained model.pkl")
    args = parser.parse_args()
    restore_model(args.model_path)
