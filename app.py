from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from config import collection

app = FastAPI()

# Pydantic model for request body validation
class House(BaseModel):
    house_id: str
    area: int
    bedrooms: int
    location: str
    price: int

@app.get("/")
def read_root():
    return {"message": "Welcome to House Price API"}

@app.get("/houses")
def get_houses():
    houses = list(collection.find({}, {"_id": 0}))
    return {"houses": houses}

@app.post("/houses")
def add_house(house: House):
    # Check if house_id already exists (optional)
    existing = collection.find_one({"house_id": house.house_id})
    if existing:
        raise HTTPException(status_code=400, detail="House with this ID already exists.")

    # Insert new house document
    collection.insert_one(house.dict())
    return {"message": "House added successfully", "house": house}

