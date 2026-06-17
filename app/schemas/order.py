import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from app.models.order import OrderStatus
from app.schemas.customer import CustomerRead
from app.schemas.product import ProductRead


class OrderItemCreate(BaseModel):
    product_id: uuid.UUID
    quantity: int = Field(gt=0)


class OrderCreate(BaseModel):
    customer_id: uuid.UUID
    items: list[OrderItemCreate] = Field(min_length=1)


class OrderItemRead(BaseModel):
    id: uuid.UUID
    product_id: uuid.UUID
    quantity: int
    unit_price: Decimal
    line_total: Decimal
    product: ProductRead

    model_config = {"from_attributes": True}


class OrderRead(BaseModel):
    id: uuid.UUID
    customer_id: uuid.UUID
    order_date: datetime
    total_amount: Decimal
    status: OrderStatus
    created_at: datetime
    customer: CustomerRead
    items: list[OrderItemRead]

    model_config = {"from_attributes": True}
