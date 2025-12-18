"""
FastAPI Example Service for Backstage
=====================================

This is an example FastAPI service demonstrating full Backstage integration
including GitHub Actions CI/CD, ArgoCD deployment, and TechDocs documentation.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="FastAPI Example Service",
    description="Example FastAPI microservice for Backstage",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Models
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    price: float
    description: Optional[str] = None


class ItemCreate(BaseModel):
    name: str
    price: float
    description: Optional[str] = None


# In-memory database
items_db: List[Item] = [
    Item(id=1, name="Laptop", price=999.99, description="High-performance laptop"),
    Item(id=2, name="Mouse", price=29.99, description="Wireless mouse"),
    Item(id=3, name="Keyboard", price=79.99, description="Mechanical keyboard"),
]
item_counter = 4


@app.get("/")
async def root():
    """Root endpoint returning welcome message."""
    return {
        "message": "Welcome to FastAPI Example Service",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for Kubernetes probes."""
    return {"status": "healthy"}


@app.get("/ready")
async def readiness_check():
    """Readiness check endpoint for Kubernetes probes."""
    return {"status": "ready"}


@app.get("/items", response_model=List[Item])
async def get_items():
    """Get all items."""
    return items_db


@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    """Get a specific item by ID."""
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.post("/items", response_model=Item, status_code=201)
async def create_item(item: ItemCreate):
    """Create a new item."""
    global item_counter
    new_item = Item(
        id=item_counter,
        name=item.name,
        price=item.price,
        description=item.description,
    )
    items_db.append(new_item)
    item_counter += 1
    return new_item


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemCreate):
    """Update an existing item."""
    for idx, existing_item in enumerate(items_db):
        if existing_item.id == item_id:
            updated_item = Item(
                id=item_id,
                name=item.name,
                price=item.price,
                description=item.description,
            )
            items_db[idx] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    """Delete an item."""
    for idx, item in enumerate(items_db):
        if item.id == item_id:
            items_db.pop(idx)
            return {"message": "Item deleted successfully"}
    raise HTTPException(status_code=404, detail="Item not found")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
