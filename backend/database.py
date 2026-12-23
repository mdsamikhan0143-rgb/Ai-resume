import os
from pathlib import Path
from pymongo import MongoClient
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)

MONGO_URL = os.getenv("MONGO_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

print("ENV FILE EXISTS:", ENV_PATH.exists())
print("MONGO URL:", bool(MONGO_URL))
print("DATABASE NAME:", DATABASE_NAME)

if not MONGO_URL:
    raise ValueError("MONGO_URL is missing from .env file")

if not DATABASE_NAME:
    raise ValueError("DATABASE_NAME is missing from .env file")

client = MongoClient(MONGO_URL)

db = client[DATABASE_NAME]

resume_collection = db["resume_analysis"]