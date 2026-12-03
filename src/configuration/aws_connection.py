import boto3
import os
from pathlib import Path

from botocore.config import Config
from dotenv import load_dotenv

from src.constants import AWS_SECRET_ACCESS_KEY, AWS_ACCESS_KEY_ID, REGION_NAME


class S3Client:

    s3_client=None
    s3_resource = None
    def __init__(self, region_name=REGION_NAME):
        """
        Load S3 credentials and an optional endpoint from the environment or project .env.
        Set AWS_ENDPOINT_URL (or AWS_ENDPOINT_URL_S3) to use LocalStack.
        """

        load_dotenv(Path(__file__).resolve().parents[2] / ".env")

        if S3Client.s3_resource==None or S3Client.s3_client==None:
            __access_key_id = os.getenv(AWS_ACCESS_KEY_ID )
            __secret_access_key = os.getenv(AWS_SECRET_ACCESS_KEY )
            if __access_key_id is None:
                raise Exception(f"Environment variable: {AWS_ACCESS_KEY_ID} is not set.")
            if __secret_access_key is None:
                raise Exception(f"Environment variable: {AWS_SECRET_ACCESS_KEY} is not set.")

            endpoint_url = os.getenv("AWS_ENDPOINT_URL_S3") or os.getenv("AWS_ENDPOINT_URL")
            endpoint_options = {}
            if endpoint_url:
                endpoint_options = {
                    "endpoint_url": endpoint_url,
                    "config": Config(s3={"addressing_style": "path"}),
                }

            S3Client.s3_resource = boto3.resource('s3',
                                            aws_access_key_id=__access_key_id,
                                            aws_secret_access_key=__secret_access_key,
                                            region_name=region_name,
                                            **endpoint_options
                                            )
            S3Client.s3_client = boto3.client('s3',
                                        aws_access_key_id=__access_key_id,
                                        aws_secret_access_key=__secret_access_key,
                                        region_name=region_name,
                                        **endpoint_options
                                        )
        self.s3_resource = S3Client.s3_resource
        self.s3_client = S3Client.s3_client
