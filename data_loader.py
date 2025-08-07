from pymongo import MongoClient # type: ignore
import pandas as pd

def get_database():
    client = MongoClient("mongodb://localhost:27017/")
    return client["house_price_db"]


def load_data():
    db = get_database()
    collection = db["house_data"]
    data = list(collection.find({}, {"_id": 0})) 
    return pd.DataFrame(data)


if __name__ == "__main__":
    df = load_data()
    print(df.head())
