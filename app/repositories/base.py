from typing import Generic, TypeVar

from sqlalchemy import Select, asc, desc, func, or_, select
from sqlalchemy.orm import Session

ModelT = TypeVar("ModelT")


class BaseRepository(Generic[ModelT]):
    model: type[ModelT]
    searchable_fields: tuple = ()
    sortable_fields: set[str] = {"created_at", "updated_at", "name"}

    def __init__(self, db: Session):
        self.db = db

    def get(self, item_id):
        return self.db.get(self.model, item_id)

    def list(self, page: int, size: int, search: str | None, sort_by: str, sort_order: str):
        stmt: Select = select(self.model)
        if search and self.searchable_fields:
            stmt = stmt.where(or_(*(field.ilike(f"%{search}%") for field in self.searchable_fields)))

        total = self.db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        sort_column = getattr(self.model, sort_by, getattr(self.model, "created_at"))
        stmt = stmt.order_by(desc(sort_column) if sort_order == "desc" else asc(sort_column))
        items = self.db.scalars(stmt.offset((page - 1) * size).limit(size)).all()
        return items, total

    def create(self, data: dict):
        item = self.model(**data)
        self.db.add(item)
        self.db.flush()
        self.db.refresh(item)
        return item

    def update(self, item: ModelT, data: dict):
        for key, value in data.items():
            setattr(item, key, value)
        self.db.flush()
        self.db.refresh(item)
        return item

    def delete(self, item: ModelT) -> None:
        self.db.delete(item)
        self.db.flush()
