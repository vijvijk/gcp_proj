from google.cloud import storage
import os
from dotenv import load_dotenv

load_dotenv()

service_account_json_path = os.environ["GCP_SERVICE_ACCOUNT_PATH"]

bucket_name = os.environ["GCS_BUCKET_NAME"]

print(f"service_account_json_path {service_account_json_path}")
print(f"bucket_name  {bucket_name}")

storage_client = storage.Client.from_service_account_json(service_account_json_path)

def create_bucket(bucket_name):
    """ Create a new bucket"""
    bucket = storage_client.create_bucket(bucket_name)
    print("Bucket is created")
    
create_bucket(bucket_name)

