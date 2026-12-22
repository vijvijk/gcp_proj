from google.cloud import storage
import os
from dotenv import load_dotenv

load_dotenv()

service_account_json_path = os.environ["GCP_SERVICE_ACCOUNT_PATH"]

bucket_name = os.environ["GCS_BUCKET_NAME"]

print(f"service_account_json_path {service_account_json_path}")
print(f"bucket_name  {bucket_name}")

storage_client = storage.Client.from_service_account_json(service_account_json_path)

def upload_blob(bucket_name, source_file_name, destination_blob_name):
    """ Upload a file to the bucket. """
    print(bucket_name, source_file_name, destination_blob_name)
    
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(source_file_name)

#try: 
upload_blob(
    bucket_name, "./cloud_storage/industry.csv", "cloud_storage/industry.csv"
)
#except Exception as e: 
#    print(type(e).__name__)
