from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate
from fastapi import HTTPException


def get_all_items(db: Session, skip: int = 0, limit: int = 100) -> List[Item]:
    return db.query(Item).offset(skip).limit(limit).all()


def get_item_by_id(db: Session, item_id: int) -> Optional[Item]:
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


def get_items_by_owner(db: Session, owner_id: int) -> List[Item]:
    return db.query(Item).filter(Item.owner_id == owner_id).all()


def create_item(db: Session, item_data: ItemCreate) -> Item:
    item = Item(**item_data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_item(db: Session, item_id: int, item_data: ItemUpdate) -> Item:
    item = get_item_by_id(db, item_id)
    update_data = item_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item_id: int) -> dict:
    item = get_item_by_id(db, item_id)
    db.delete(item)
    db.commit()
    return {"message": f"Item {item_id} deleted successfully"}
