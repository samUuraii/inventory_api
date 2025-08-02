from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

#Load environment variables from .env
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

#Connection string format for MySQL
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

#Create SQLAlchemy engine
engine = create_engine(DATABASE_URL) #Connection opener

#Create Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Base class for models
Base = declarative_base() #Used to actually map any model class to an actual table

#Dependency for getting DB session in routes
def get_db():
    db = SessionLocal()
    try:
        yield db #Give this session to whoever needs it
    finally:
        db.close() #close after