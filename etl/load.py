
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


def load_to_postgres(df, table_name):

    user = "postgres"
    password = "Kunal@143"
    host = "localhost"
    port = 5432
    db_name = "dummyjson"

    connection_url = URL.create(
        drivername="postgresql+psycopg",
        username=user,
        password=password,
        host=host,
        port=port,
        database=db_name
    )

    engine = create_engine(connection_url)

    print(f"Loading {table_name} table...")

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} loaded successfully!")

    engine.dispose()
