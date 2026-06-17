from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.customer import Customer
from app.models.order import Order
from app.models.product import Product


class DashboardService:
    def __init__(self, db: Session):
        self.db = db

    def summary(self):
        threshold = get_settings().low_stock_threshold
        total_products = self.db.scalar(select(func.count(Product.id))) or 0
        total_customers = self.db.scalar(select(func.count(Customer.id))) or 0
        total_orders = self.db.scalar(select(func.count(Order.id))) or 0
        total_revenue = self.db.scalar(select(func.coalesce(func.sum(Order.total_amount), 0))) or Decimal("0.00")
        total_stock = self.db.scalar(select(func.coalesce(func.sum(Product.stock_quantity), 0))) or 0
        low_stock_products = self.db.scalars(
            select(Product).where(Product.stock_quantity <= threshold).order_by(Product.stock_quantity.asc()).limit(10)
        ).all()
        return {
            "total_products": total_products,
            "total_customers": total_customers,
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "total_stock": total_stock,
            "low_stock_products": low_stock_products,
        }
