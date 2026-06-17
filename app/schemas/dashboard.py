from decimal import Decimal

from pydantic import BaseModel

from app.schemas.product import ProductRead


class InventorySummary(BaseModel):
    total_products: int
    total_stock: int
    low_stock_products: list[ProductRead]


class SalesSummary(BaseModel):
    total_orders: int
    total_revenue: Decimal


class DashboardSummary(BaseModel):
    total_products: int
    total_customers: int
    total_orders: int
    total_revenue: Decimal
    total_stock: int
    low_stock_products: list[ProductRead]
