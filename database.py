from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

db = client[os.getenv("DB_NAME")]

events_collection = db["events_collection"]

print("MONGO_URI =", os.getenv("MONGO_URI"))
print("DB_NAME =", os.getenv("DB_NAME"))
