import gspread
from google.oauth2.service_account import Credentials
import config

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

def get_cities_and_dates():
    creds = Credentials.from_service_account_file(
        config.CREDENTIALS_PATH,
        scopes=SCOPES
    )
    client = gspread.authorize(creds)
    sheet = client.open(config.SPREADSHEET_NAME).sheet1
    records = sheet.get_all_records()
    return records