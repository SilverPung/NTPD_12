import pandas as pd
from sqlalchemy import create_engine
import time

# Oczekiwanie na pełne uruchomienie bazy PostgreSQL
print("Oczekiwanie na bazę danych...")
time.sleep(10)

engine = create_engine("postgresql+psycopg2://bi:bi@postgres:5432/ntpd")

df = pd.read_csv("/app/transactions.csv")
df['event_time'] = pd.to_datetime(df['event_time'])
df.to_sql("transactions", engine, if_exists="replace", index=False)

print("SUKCES! Załadowano wierszy:", len(df))