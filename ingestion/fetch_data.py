import requests
import json
import os
from datetime import datetime
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Azure details
STORAGE_ACCOUNT = os.getenv("AZURE_STORAGE_ACCOUNT")
STORAGE_KEY = os.getenv("AZURE_STORAGE_KEY")
CONTAINER_NAME = os.getenv("CONTAINER_NAME")

# API details
API_URL = "https://api.coingecko.com/api/v3/simple/price"
PARAMS = {
    "ids": "bitcoin",
    "vs_currencies": "usd"
}

# 1. Fetch data from API
response = requests.get(API_URL, params=PARAMS)
response.raise_for_status()
data = response.json()

# 2. Add ingestion timestamp
data["ingested_at"] = datetime.utcnow().isoformat()

# 3. Create blob path (Bronze layer)
date = datetime.utcnow().strftime("%Y-%m-%d")
time = datetime.utcnow().strftime("%H%M%S")

blob_path = f"bronze/coingecko/ingestion_date={date}/price_{time}.json"

# 4. Connect to Azure Blob Storage
blob_service_client = BlobServiceClient(
    account_url=f"https://{STORAGE_ACCOUNT}.blob.core.windows.net",
    credential=STORAGE_KEY
)

blob_client = blob_service_client.get_blob_client(
    container=CONTAINER_NAME,
    blob=blob_path
)

# 5. Upload data
blob_client.upload_blob(json.dumps(data), overwrite=True)

print("✅ Data successfully uploaded to Azure Data Lake")
print("📂 Blob path:", blob_path)
