# MlopsProject1

To use S3 in LocalStack, set these values in the project `.env` file:

```dotenv
AWS_ENDPOINT_URL=http://localhost:4566
AWS_ACCESS_KEY_ID_env=<your-localstack-access-key>
AWS_SECRET_ACCESS_KEY_env=<your-localstack-secret-key>
```

Use the credentials for the LocalStack account containing the `my-model-mlopsproj`
bucket. Both the S3 client and resource use this endpoint with path-style addressing.
`AWS_ENDPOINT_URL_S3`, when set, takes precedence over `AWS_ENDPOINT_URL`.
With neither endpoint set, Boto3 uses its normal AWS endpoint configuration.

Restart the Python process after changing the endpoint or credentials because S3
connections are cached. With LocalStack running and the bucket created, run:

```powershell
python demo.py
```
