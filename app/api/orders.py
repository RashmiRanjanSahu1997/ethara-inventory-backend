import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.common import PaginatedResponse
from app.schemas.order import OrderCreate, OrderRead
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    return OrderService(db).create_order(payload)


@router.get("", response_model=PaginatedResponse[OrderRead])
def list_orders(page: int = 1, size: int = 20, sort_by: str = "created_at", sort_order: str = "desc", db: Session = Depends(get_db)):
    items, total = OrderService(db).list_orders(page, size, sort_by, sort_order)
    return {"items": items, "total": total, "page": page, "size": size}


@router.get("/{order_id}", response_model=OrderRead)
def get_order(order_id: uuid.UUID, db: Session = Depends(get_db)):
    return OrderService(db).get_order(order_id)
