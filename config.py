from pymongo import MongoClient # type: ignore


MONGO_URI = "mongodb://localhost:27017/"

DATABASE_NAME = "house_price_db"
COLLECTION_NAME = "house_data"


client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]
