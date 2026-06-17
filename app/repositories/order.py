from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.order import Order
from app.repositories.base import BaseRepository


class OrderRepository(BaseRepository[Order]):
    model = Order
    sortable_fields = {"created_at", "order_date", "total_amount", "status"}

    def get_with_details(self, order_id):
        return self.db.scalar(
            select(Order)
            .where(Order.id == order_id)
            .options(selectinload(Order.customer), selectinload(Order.items).selectinload("*"))
        )

    def list_with_details(self, page: int, size: int, sort_by: str, sort_order: str):
        items, total = self.list(page, size, None, sort_by, sort_order)
        for item in items:
            item.customer
            item.items
        return items, total
