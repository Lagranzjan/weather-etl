from google.cloud import bigquery
from google.oauth2.service_account import Credentials
from datetime import datetime
import config

SCOPES = ["https://www.googleapis.com/auth/bigquery"]


def get_bq_client():
    creds = Credentials.from_service_account_file(
        config.CREDENTIALS_PATH,
        scopes=SCOPES
    )
    return bigquery.Client(project=config.PROJECT_ID, credentials=creds)


def log_event(miasto, data, status, error_message=None):
    client = get_bq_client()
    table_id = f"{config.PROJECT_ID}.{config.DATASET_ID}.{config.TABLE_LOGS}"
    rows = [{
        "timestamp": datetime.utcnow().isoformat(),
        "miasto": miasto,
        "data": data,
        "status": status,
        "error_message": error_message or ""
    }]
    job = client.load_table_from_json(rows, table_id)
    job.result()