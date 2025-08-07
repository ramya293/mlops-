from pymongo import MongoClient # type: ignore

def insert_sample_data():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["house_price_db"]
    collection = db["house_data"]

    collection.insert_many([
        {
            "house_id": "H001",
            "area": 1200,
            "bedrooms": 3,
            "location": "Urban",
            "price": 150000
        },
        {
            "house_id": "H002",
            "area": 800,
            "bedrooms": 2,
            "location": "SubUrban",
            "price": 95000
        },
        {
            "house_id": "H003",
            "area": 1800,
            "bedrooms": 4,
            "location": "Urban",
            "price": 195000
        }
    ])
    print("Sample data inserted successfully.")

if __name__ == "__main__":
    insert_sample_data()

