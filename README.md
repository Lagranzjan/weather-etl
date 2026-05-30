# Weather ETL Pipeline

ETL pipeline that fetches city data from Google Sheets, enriches it with geographic and weather data from Open-Meteo API, and stores results in BigQuery.

## Architecture
## Features

- Fetches city and date data from Google Sheets
- Retrieves coordinates via Open-Meteo Geocoding API
- Fetches hourly and daily weather data for each city and date
- Stores results in two separate BigQuery tables (daily and hourly)
- Logs all events (success/error) to a dedicated BigQuery table
- Prevents duplicate entries

## Project Structure
## Setup

1. Clone the repository
2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
venv\Scripts\activate
pip install gspread google-auth google-cloud-bigquery requests pandas
```
3. Add your `credentials.json` (Google Cloud Service Account key) to the project folder
4. Update `config.py` with your GCP project ID
5. Create a Google Sheets spreadsheet named `weather_cities` with columns `miasto` and `data`
6. Share the spreadsheet with your service account email

## Usage

```bash
python main.py
```

## BigQuery Tables

- `daily_weather` – daily temperature stats, precipitation, sunrise/sunset
- `hourly_weather` – hourly temperatures for each city and date
- `etl_logs` – logs with status and error messages for each run
