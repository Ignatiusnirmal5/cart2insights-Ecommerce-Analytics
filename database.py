import os
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from dotenv import load_dotenv

# .env (No Hardcoding!)
load_dotenv(override=True)

def get_engine():
    user = os.getenv("DB_USER", "root")
    password = quote_plus(os.getenv("DB_PASSWORD", ""))
    host = os.getenv("DB_HOST", "localhost")
    db = os.getenv("DB_NAME", "cart2insights")
    return create_engine(f"mysql+pymysql://{user}:{password}@{host}/{db}")

def run_query(query):
    engine = get_engine()
    return pd.read_sql(query, engine)