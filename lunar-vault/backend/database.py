from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# NOTE: This connection string should be loaded from environment variables
# in a real-world application for security and flexibility.
SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/lunar_vault"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
