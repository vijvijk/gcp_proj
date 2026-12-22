# Google Cloud Platform Python Examples

This repository contains small Python examples for working with Google Cloud
Storage, BigQuery, Pub/Sub, and Dataflow.

## Prerequisites

- Conda installed (for example, Miniconda or Anaconda)
- A Google Cloud project
- A service account with the required permissions
- The Google Cloud APIs enabled for the services you use

Create and activate a Conda environment from the repository root:

```powershell
conda create --name gcp-proj python=3.10 -y
conda activate gcp-proj
python -m pip install --upgrade pip
python -m pip install google-cloud-storage google-cloud-bigquery google-cloud-pubsub "apache-beam[gcp]" python-dotenv
```

If `conda activate` is not available in PowerShell, run `conda init powershell`,
restart the terminal, and activate the environment again. To leave the
environment when you are done, run `conda deactivate`.

The Conda environment provides Python; install the Google Cloud and Beam
packages into it with pip as shown above.

Create a service account key and store it outside the repository. Then copy
`.env.template` to `.env`, replace its example values, and add the remaining
settings shown here:

```dotenv
GCP_SERVICE_ACCOUNT_PATH=C:\path\to\service-account.json
GCP_PROJECT_ID=your-project-id
GCP_REGION=us-central1
GCP_ZONE=us-central1-a

GCS_BUCKET_NAME=your-globally-unique-bucket-name
BQ_DATASET_NAME=your_dataset
BQ_TABLE_NAME=your_table
TOPIC_NAME=your-topic
SUBSCRIPTION_NAME=your-subscription
```

Do not commit `.env` or the service account JSON file.

Run the examples from the repository root.

## Cloud Storage

Create a bucket:

```powershell
python cloud_storage/create_bucket.py
```

Upload `cloud_storage/industry.csv`:

```powershell
python cloud_storage/upload_file.py
```

Download the uploaded object as `cloud_storage/industrydownload.csv`:

```powershell
python cloud_storage/download_file.py
```

The Cloud Storage scripts use `GCP_SERVICE_ACCOUNT_PATH` and
`GCS_BUCKET_NAME` from `.env`.

## BigQuery

Create the configured dataset and table:

```powershell
python bigquery/create_table.py
```

Load `bigquery/customers.csv` into `GCP_PROJECT_ID.BQ_DATASET_NAME.BQ_TABLE_NAME`:

```powershell
python bigquery/write_data.py
```

Run the sample query:

```powershell
python bigquery/run_query.py
```

The BigQuery scripts use `GCP_SERVICE_ACCOUNT_PATH`, `GCP_PROJECT_ID`,
`BQ_DATASET_NAME`, and `BQ_TABLE_NAME`. Review the dataset and table names in
the scripts before running `run_query.py`, as that script currently contains
sample dataset and table values.

## Pub/Sub

Create the topic and subscription, then publish four sample messages. The
script includes a five-second subscriber, but its call is commented out by
default:

```powershell
python pub_sub/publish_subscribe_data.py
```

The script uses `GCP_SERVICE_ACCOUNT_PATH`, `GCP_PROJECT_ID`, `TOPIC_NAME`,
and `SUBSCRIPTION_NAME` from `.env`.

## Dataflow

`dataflow/pubsub_to_pubsub.py` reads from a Pub/Sub topic, converts each text
payload to uppercase, and publishes the result to another topic.

Run it locally:

```powershell
python dataflow/pubsub_to_pubsub.py `
  --input_topic projects/your-project/topics/input-topic `
  --output_topic projects/your-project/topics/output-topic
```

Run it on Google Cloud Dataflow:

```powershell
python dataflow/pubsub_to_pubsub.py `
  --runner DataflowRunner `
  --project your-project-id `
  --region us-central1 `
  --temp_location gs://your-bucket/temp `
  --job_name pubsub-to-pubsub-uppercase `
  --input_topic projects/your-project/topics/input-topic `
  --output_topic projects/your-project/topics/output-topic
```

The temporary location must point to a Cloud Storage bucket, and the service
account or user running the job needs Pub/Sub and Dataflow permissions.
