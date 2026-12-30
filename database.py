from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Store the database in a file beside this code.
DATABASE_URL = "sqlite:///./items.db"

# Create the connection to SQLite.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database sessions for reading and writing data.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database table definitions.
Base = declarative_base()