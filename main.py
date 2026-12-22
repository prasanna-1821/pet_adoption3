from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "welcome to pet Adoption System"
    }
from pydantic import BaseModel

# Pet details
class Pet(BaseModel):
    id: int
    name: str
    animal: str
    breed: str
    age: int

# Temporary pet storage
pets = []

# Add pet
@app.post("/pets")
def add_pet(pet: Pet):
    pets.append(pet)
    return {
        "message": "Pet added successfully",
        "pet": pet
    }

# View all pets
@app.get("/pets")
def get_pets():
    return pets

# Search pet by ID
@app.get("/pets/{pet_id}")
def get_pet(pet_id: int):
    for pet in pets:
        if pet.id == pet_id:
            return pet

    return {"message": "Pet not found"}

# Adopt pet
@app.put("/adopt/{pet_id}")
def adopt_pet(pet_id: int):
    for pet in pets:
        if pet.id == pet_id:
            return {
                "message": f"{pet.name} adoption request received"
            }

    return {"message": "Pet not found"}

# Delete pet
@app.delete("/pets/{pet_id}")
def delete_pet(pet_id: int):
    for pet in pets:
        if pet.id == pet_id:
            pets.remove(pet)
            return {"message": "Pet deleted successfully"}

    return {"message": "Pet not found"}