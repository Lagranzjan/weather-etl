from google.cloud import bigquery
import config
from utils.logger import get_bq_client

def create_tables_if_not_exist():
    client = get_bq_client()

    # Tabela dzienna
    daily_schema = [
        bigquery.SchemaField("miasto", "STRING"),
        bigquery.SchemaField("kraj", "STRING"),
        bigquery.SchemaField("data", "STRING"),
        bigquery.SchemaField("latitude", "FLOAT"),
        bigquery.SchemaField("longitude", "FLOAT"),
        bigquery.SchemaField("temp_max", "FLOAT"),
        bigquery.SchemaField("temp_min", "FLOAT"),
        bigquery.SchemaField("temp_mean", "FLOAT"),
        bigquery.SchemaField("precipitation_sum", "FLOAT"),
        bigquery.SchemaField("sunrise", "STRING"),
        bigquery.SchemaField("sunset", "STRING"),
    ]

    # Tabela godzinowa
    hourly_schema = [
        bigquery.SchemaField("miasto", "STRING"),
        bigquery.SchemaField("data", "STRING"),
        bigquery.SchemaField("latitude", "FLOAT"),
        bigquery.SchemaField("longitude", "FLOAT"),
        bigquery.SchemaField("datetime", "STRING"),
        bigquery.SchemaField("temperature", "FLOAT"),
    ]

    # Tabela logów
    logs_schema = [
        bigquery.SchemaField("timestamp", "STRING"),
        bigquery.SchemaField("miasto", "STRING"),
        bigquery.SchemaField("data", "STRING"),
        bigquery.SchemaField("status", "STRING"),
        bigquery.SchemaField("error_message", "STRING"),
    ]

    tables = {
        config.TABLE_DAILY: daily_schema,
        config.TABLE_HOURLY: hourly_schema,
        config.TABLE_LOGS: logs_schema,
    }

    for table_name, schema in tables.items():
        table_id = f"{config.PROJECT_ID}.{config.DATASET_ID}.{table_name}"
        table = bigquery.Table(table_id, schema=schema)
        client.create_table(table, exists_ok=True)
        print(f"Tabela {table_name} gotowa")


def record_exists(client, table_name, miasto, data):
    query = f"""
        SELECT COUNT(*) as cnt
        FROM `{config.PROJECT_ID}.{config.DATASET_ID}.{table_name}`
        WHERE miasto = '{miasto}' AND data = '{data}'
    """
    result = client.query(query).result()
    for row in result:
        return row.cnt > 0
    return False


def insert_daily(row):
    client = get_bq_client()
    if record_exists(client, config.TABLE_DAILY, row["miasto"], row["data"]):
        print(f"Daily już istnieje: {row['miasto']} {row['data']} - pomijam")
        return
    table_id = f"{config.PROJECT_ID}.{config.DATASET_ID}.{config.TABLE_DAILY}"
    job = client.load_table_from_json([row], table_id)
    job.result()

def insert_hourly(rows):
    client = get_bq_client()
    if not rows:
        return
    miasto = rows[0]["miasto"]
    data = rows[0]["data"]
    if record_exists(client, config.TABLE_HOURLY, miasto, data):
        print(f"Hourly już istnieje: {miasto} {data} - pomijam")
        return
    table_id = f"{config.PROJECT_ID}.{config.DATASET_ID}.{config.TABLE_HOURLY}"
    job = client.load_table_from_json(rows, table_id)
    job.result()