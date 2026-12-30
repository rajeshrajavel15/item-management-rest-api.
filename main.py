from fastapi import Depends, FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

import models
from database import Base, SessionLocal, engine

app = FastAPI()

# Create the items table if it doesn't exist.
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Item(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)


class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    price: float | None = Field(default=None, gt=0)


def item_to_dict(item):
    return {
        "id": item.id,
        "name": item.name,
        "price": item.price,
    }


@app.get("/")
def home():
    return {"message": "My API is running"}


@app.get("/about")
def about():
    return {"message": "This is my first REST API"}


@app.get("/items")
def list_items(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, gt=0, le=100),
    search: str | None = Query(default=None, min_length=1),
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    db: Session = Depends(get_db),
):
    query = db.query(models.ItemDB)

    if search:
        query = query.filter(models.ItemDB.name.ilike(f"%{search}%"))

    if min_price is not None:
        query = query.filter(models.ItemDB.price >= min_price)

    if max_price is not None:
        query = query.filter(models.ItemDB.price <= max_price)

    saved_items = query.offset(skip).limit(limit).all()
    return [item_to_dict(item) for item in saved_items]

@app.get("/items/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.ItemDB).filter(
        models.ItemDB.id == item_id
    ).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return item_to_dict(item)


@app.post("/items", status_code=201)
def create_item(item: Item, db: Session = Depends(get_db)):
    saved_item = models.ItemDB(name=item.name, price=item.price)
    db.add(saved_item)
    db.commit()
    db.refresh(saved_item)
    return item_to_dict(saved_item)


@app.patch("/items/{item_id}")
def update_item(
    item_id: int,
    changes: ItemUpdate,
    db: Session = Depends(get_db),
):
    item = db.query(models.ItemDB).filter(
        models.ItemDB.id == item_id
    ).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    for field, value in changes.model_dump(exclude_unset=True).items():
        setattr(item, field, value)

    db.commit()
    db.refresh(item)
    return item_to_dict(item)


@app.put("/items/{item_id}")
def replace_item(
    item_id: int,
    new_item: Item,
    db: Session = Depends(get_db),
):
    item = db.query(models.ItemDB).filter(
        models.ItemDB.id == item_id
    ).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    item.name = new_item.name
    item.price = new_item.price

    db.commit()
    db.refresh(item)
    return item_to_dict(item)


@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.ItemDB).filter(
        models.ItemDB.id == item_id
    ).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = item_to_dict(item)
    db.delete(item)
    db.commit()

    return {"message": "Item deleted", "item": deleted_item}