
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# Wczytanie pliku .env z głównego folderu projektu
ENV_PATH = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(ENV_PATH)


# Pobranie danych połączenia ze zmiennych środowiskowych
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

# Utworzenie silnika SQLAlchemy
engine = create_engine(DATABASE_URL, echo=True)


def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database(), current_user")
            )

            print("Connection successful!")
            print(result.fetchone())

    except Exception as error:
        print(f"Connection failed: {error}")


if __name__ == "__main__":
    test_connection()
