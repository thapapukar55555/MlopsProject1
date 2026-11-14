import os
import certifi
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

url = os.getenv("MONGODB_URL")

if not url:
    raise RuntimeError("MONGODB_URL is missing")

# Test 1: Default TLS certificate settings
try:
    print("Testing default TLS settings...")
    client = MongoClient(url, serverSelectionTimeoutMS=10000)
    client.admin.command("ping")
    print("SUCCESS: Default TLS connection works!")
    client.close()

except Exception as e:
    print("Default TLS failed:", str(e)[:500])

# Test 2: Explicit certifi CA bundle
try:
    print("\nTesting certifi CA bundle...")
    client = MongoClient(
        url,
        tlsCAFile=certifi.where(),
        serverSelectionTimeoutMS=10000
    )
    client.admin.command("ping")
    print("SUCCESS: Certifi TLS connection works!")
    client.close()

except Exception as e:
    print("Certifi TLS failed:", str(e)[:500])