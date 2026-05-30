from extract.sheets import get_cities_and_dates
from extract.weather_api import get_coordinates, get_weather
from transform.transform import transform_daily, transform_hourly
from load.bigquery import create_tables_if_not_exist, insert_daily, insert_hourly
from utils.logger import log_event

def main():
    print("Tworzenie tabel w BigQuery...")
    create_tables_if_not_exist()

    print("Pobieranie danych z Google Sheets...")
    records = get_cities_and_dates()

    for record in records:
        miasto = record["miasto"]
        data = record["data"]
        print(f"\nPrzetwarzanie: {miasto} {data}")

        try:
            # Pobierz współrzędne
            coords = get_coordinates(miasto)
        except ValueError as e:
            print(f"Błędne miasto: {e}")
            log_event(miasto, data, "error", str(e))
            continue
        except Exception as e:
            print(f"Błąd geocoding API: {e}")
            log_event(miasto, data, "error", str(e))
            continue

        try:
            # Pobierz dane pogodowe
            weather_data = get_weather(coords["latitude"], coords["longitude"], data)
        except Exception as e:
            print(f"Błąd weather API: {e}")
            log_event(miasto, data, "error", str(e))
            continue

        try:
            # Transformacja i zapis
            daily_row = transform_daily(miasto, data, coords, weather_data)
            hourly_rows = transform_hourly(miasto, data, coords, weather_data)

            insert_daily(daily_row)
            insert_hourly(hourly_rows)

            log_event(miasto, data, "success")
            print(f"OK: {miasto} {data}")

        except Exception as e:
            print(f"Błąd zapisu: {e}")
            log_event(miasto, data, "error", str(e))

if __name__ == "__main__":
    main()