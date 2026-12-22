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

### not working 
def write_data(dataset_name, table_name, data):
    print("writing data into ", dataset_name, table_name)
    dataset_ref = bigquery_client.dataset(dataset_name)
    table_ref = bigquery_client.get_table(table_name)
    table= bigquery_client.get_table(table_ref)
    errors = bigquery_client.insert_rows(table, data)
    if errors:
        print(errors)
    else: 
        print("new rows are added")
    

def read_csv(csv_file_path):
    with open (csv_file_path, "r") as f : 
        reader = csv.reader(f, delimiter=",")
        data = list(reader)[1:]
        return data
        
job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.CSV,
    skip_leading_rows=1,     # Skip the header row if your CSV has one
    autodetect=True          # Automatically guess data types (Integer, String, etc.)
)
#data = read_csv(csv_file_path)
#print(data)
#write_data(dataset_name, table_name, data)
dataset_ref = bigquery_client.dataset(dataset_name)
table_ref = bigquery_client.get_table(table_name)
table= bigquery_client.get_table(table_ref)
#table_id = "project_id"
print(dataset_ref,table_ref , table)
with open (csv_file_path, "rb") as f: 
    load_job= bigquery_client.load_table_from_file(f, table_id, job_config=job_config
    )
    
load_job.result()
print(f"Successfully! loaded rows are {table_name}")