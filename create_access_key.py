import boto3

iam = boto3.client(
    "iam",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

# Create IAM user if it does not exist
try:
    iam.create_user(UserName="FirstProject")
    print("IAM user created successfully")

except iam.exceptions.EntityAlreadyExistsException:
    print("IAM user already exists")

# Generate access key
response = iam.create_access_key(
    UserName="FirstProject"
)

print(response["AccessKey"])