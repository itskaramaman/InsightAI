from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Item(BaseModel):
    name: str
    count: int


@app.get("/")
def root():
    return {"message": "Server is running!"}


items: List[Item] = [Item(name="apple", count=5), Item(name="milk", count=2), Item(name="banana", count=12)]


@app.get("/items", response_model=List[Item])
async def get_items():
    return items


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id < 0 or item_id >= len(items) :
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]



@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return items


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    items[item_id] = item
    return items


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if len(items) < item_id:
        return items
    items.pop(item_id - 1)
    return items
    

