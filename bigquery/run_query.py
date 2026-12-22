from google.cloud import bigquery
from google.api_core.exceptions import Conflict
import os
from dotenv import load_dotenv
import csv

load_dotenv()

service_account_json_path = os.environ["GCP_SERVICE_ACCOUNT_PATH"]
csv_file_path= "./bigquery/customers.csv"
dataset_name = os.environ["BQ_DATASET_NAME"]
table_name = os.environ["BQ_TABLE_NAME"]
project_id = os.environ["GCP_PROJECT_ID"]
#table_name = os.environ["BQ_TABLE_NAME"]

print(f"service_account_json_path {service_account_json_path}")
print(f"bucket_name  {dataset_name}")
print(f"table_name  {table_name}")
print(f"project id {project_id}")
table_id = f"{project_id}.{dataset_name}.{table_name}"
print(f"table id {table_id}")
bigquery_client = bigquery.Client.from_service_account_json(service_account_json_path)

dataset_name = 'customer_date'
table_name = 'customer_data_tbl'

def run_query(query):
    result = bigquery_client.query(query)
    return result


query = f"select 'city' from {dataset_name}.{table_name} limit 1"

results = run_query(query)
for row in results:
    print(row)
    