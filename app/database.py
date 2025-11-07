from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# You can adjust this connection string depending on your setup
DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Only needed for SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
