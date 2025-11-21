from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.auth_service import AuthService
from services.match_service import MatchService
from services.scrap_service import ScrapService

app = FastAPI()

# ---------------------------
# Pydantic Models
# ---------------------------
class User(BaseModel):
    username: str
    password: str

class ScrapItem(BaseModel):
    name: str
    category: str
    weight_kg: float
    price_per_kg: float
    seller: str

# ---------------------------
# Routes
# ---------------------------

@app.get("/")
def read_root():
    return {"message": "Welcome to Scrap Trading API"}

# Register via query parameters
@app.post("/register")
def register(username: str, password: str):
    user = AuthService.register(username, password)
    if user:
        return {"message": "User registered"}
    raise HTTPException(status_code=400, detail="Username already exists")

# Login via query parameters
@app.post("/login")
def login(username: str, password: str):
    token = AuthService.login(username, password)
    if token:
        return {"token": token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# Match buyers via query parameters
@app.get("/match")
def match_buyers(category: str, min_weight: float, max_price: float):
    MatchService.register_interest({
        "category": category,
        "min_weight": min_weight,
        "max_price": max_price
    })
    matches = MatchService.find_matches(category, min_weight, max_price)
    return [
        {
            "id": i.id,
            "name": i.name,
            "weight_kg": i.weight_kg,
            "price_per_kg": i.price_per_kg,
            "seller": i.seller,
        }
        for i in matches
    ]

# Add scrap via JSON body (structured data makes sense here)
@app.post("/add")
def add_scrap(item: ScrapItem):
    new_item = ScrapService.add_scrap(item.dict())
    return {"message": "Scrap added", "id": new_item.id}

# Inventory listing via GET
@app.get("/inventory")
def list_inventory():
    items = ScrapService.list_available()
    return [
        {
            "id": i.id,
            "name": i.name,
            "category": i.category,
            "weight_kg": i.weight_kg,
            "price_per_kg": i.price_per_kg,
            "seller": i.seller,
        }
        for i in items
    ]

# Sell scrap via path + query parameter
@app.post("/sell/{item_id}")
def sell_scrap(item_id: int, buyer: str):
    item = ScrapService.sell_item(item_id, buyer)
    if item:
        return {"message": f"Sold to {buyer}"}
    raise HTTPException(status_code=404, detail="Item not found or already sold")