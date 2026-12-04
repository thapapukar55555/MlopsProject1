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

If prediction reports `NoSuchBucket`, the configured LocalStack account is missing
the bucket. An empty bucket also needs the trained `model.pkl` before prediction
can work. Restore an existing training artifact using the app's `.env` credentials:

```powershell
python restore_localstack_model.py artifact/12_03_2026_14_41_41/model_trainer/trained_model/model.pkl
python app.py
```

Choose the saved training artifact you want to serve. This command only writes to
a loopback endpoint, creates the bucket if missing, and leaves an existing model
untouched. It does not retrain the model. Run it from the project directory with
the `vehicle` environment activated.

The app reads `AWS_ACCESS_KEY_ID_env` and `AWS_SECRET_ACCESS_KEY_env`; AWS CLI
commands normally read `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` instead.
Use the same credentials for both, since LocalStack access keys select the account.
If the LocalStack container loses its saved state, restore the model again or
configure LocalStack state persistence.
