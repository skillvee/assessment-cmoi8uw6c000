from sqlalchemy import create_all_engines, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Database connection for PostgreSQL analytics mirror
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/qagent_analytics")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()