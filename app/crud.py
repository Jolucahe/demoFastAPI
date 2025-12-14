from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models


def create_item(db: Session, *, name: str, description: Optional[str], price_cents: int, is_active: bool) -> models.Item:
    item = models.Item(name=name, description=description, price_cents=price_cents, is_active=is_active)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_item(db: Session, item_id: int) -> Optional[models.Item]:
    return db.get(models.Item, item_id)


def list_items(db: Session, *, skip: int = 0, limit: int = 100) -> List[models.Item]:
    stmt = select(models.Item).offset(skip).limit(limit)
    return list(db.execute(stmt).scalars().all())


def update_item(
    db: Session,
    item: models.Item,
    *,
    name: str,
    description: Optional[str],
    price_cents: int,
    is_active: bool,
) -> models.Item:
    item.name = name
    item.description = description
    item.price_cents = price_cents
    item.is_active = is_active
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def patch_item(
    db: Session,
    item: models.Item,
    *,
    name: Optional[str] = None,
    description: Optional[str] = None,
    price_cents: Optional[int] = None,
    is_active: Optional[bool] = None,
) -> models.Item:
    if name is not None:
        item.name = name
    if description is not None:
        item.description = description
    if price_cents is not None:
        item.price_cents = price_cents
    if is_active is not None:
        item.is_active = is_active
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item: models.Item) -> None:
    db.delete(item)
    db.commit()
