# backend/utils/db_connection.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()
Base = declarative_base()

def get_db_url():
    db_type = os.getenv("DB_TYPE", "mysql")
    db_user = os.getenv("DB_USER", "fingpt_user")
    db_pass = os.getenv("DB_PASSWORD", "fingpt_pass")
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = os.getenv("DB_PORT", "3306")
    db_name = os.getenv("DB_NAME", "fingpt")
    if db_type == "mysql":
        return f"mysql+pymysql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"
    return os.getenv("DATABASE_URL", f"sqlite:///data_tier/databases/fingpt.db")

DATABASE_URL = get_db_url()
engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
