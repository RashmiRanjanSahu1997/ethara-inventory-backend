from decimal import Decimal

import pytest

from app.core.exceptions import InsufficientStockError
from app.models.customer import Customer
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderItemCreate
from app.services.order_service import OrderService


def seed_customer_and_product(db_session, stock_quantity=10):
    customer = Customer(first_name="Ada", last_name="Lovelace", email="ada@example.com")
    product = Product(sku="SKU-001", name="Notebook", price=Decimal("25.50"), stock_quantity=stock_quantity)
    db_session.add_all([customer, product])
    db_session.commit()
    return customer, product


def test_create_order_deducts_stock_and_calculates_totals(db_session):
    customer, product = seed_customer_and_product(db_session)
    payload = OrderCreate(customer_id=customer.id, items=[OrderItemCreate(product_id=product.id, quantity=3)])

    order = OrderService(db_session).create_order(payload)

    assert order.total_amount == Decimal("76.50")
    assert order.items[0].unit_price == Decimal("25.50")
    assert order.items[0].line_total == Decimal("76.50")
    assert db_session.get(Product, product.id).stock_quantity == 7


def test_create_order_rejects_insufficient_stock(db_session):
    customer, product = seed_customer_and_product(db_session, stock_quantity=2)
    payload = OrderCreate(customer_id=customer.id, items=[OrderItemCreate(product_id=product.id, quantity=3)])

    with pytest.raises(InsufficientStockError):
        OrderService(db_session).create_order(payload)
