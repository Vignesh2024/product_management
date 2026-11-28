from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=2,
    echo=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
# Test database connection
def test_database_connection():

    try:
        with engine.connect() as connection:

            connection.execute(text("SELECT 1"))

            print("================================")
            print("DATABASE CONNECTED SUCCESSFULLY!")
            print("PostgreSQL: Neon")
            print("Connection Status: ACTIVE")
            print("================================")

    except Exception as e:

        print("================================")
        print("DATABASE CONNECTION FAILED!")
        print(f"Error: {e}")
        print("================================")