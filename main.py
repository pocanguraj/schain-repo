from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Supply Chain API", version="1.0.0")

# Dummy data
inventory_data = {
    "SKU-123": {"sku": "SKU-12345", "name": "Product A", "stock": 100, "warehouse": "Chennai"},
    "SKU-456": {"sku": "SKU-456", "name": "Product B", "stock": 50, "warehouse": "Bangalore"}
}

class InventoryItem(BaseModel):
    sku: str
    name: str
    stock: int
    warehouse: str

@app.get("/inventory", response_model=List[InventoryItem])
def get_inventory(sku: Optional[str] = Query(None, description="Filter by SKU")):
    if sku:
        item = inventory_data.get(sku)
        return [item] if item else []
    return list(inventory_data.values())

@app.get("/forecast")
def get_forecast(sku: str, days: int = 7):
    base_stock = inventory_data.get(sku, {}).get("stock", 0)
    forecast = base_stock - (days * 5)
    return {"sku": sku, "days": days, "forecasted_stock": max(forecast, 0)}

@app.get("/cost")
def get_cost(sku: str, qty: int):
    unit_price = 120 if sku == "SKU-123" else 80
    total = unit_price * qty
    return {"sku": sku, "quantity": qty, "unit_price": unit_price, "total_cost": total}
