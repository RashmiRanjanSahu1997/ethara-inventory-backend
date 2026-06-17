from collections import Counter
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.exceptions import InsufficientStockError, NotFoundError
from app.models.customer import Customer
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.repositories.order import OrderRepository
from app.schemas.order import OrderCreate


class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = OrderRepository(db)

    def list_orders(self, page: int, size: int, sort_by: str, sort_order: str):
        return self.repo.list_with_details(page, size, sort_by, sort_order)

    def get_order(self, order_id):
        order = self.db.scalar(
            select(Order)
            .where(Order.id == order_id)
            .options(selectinload(Order.customer), selectinload(Order.items).selectinload(OrderItem.product))
        )
        if not order:
            raise NotFoundError("Order")
        return order

    def create_order(self, payload: OrderCreate):
        customer = self.db.get(Customer, payload.customer_id)
        if not customer:
            raise NotFoundError("Customer")

        requested_quantities = Counter()
        for item in payload.items:
            requested_quantities[item.product_id] += item.quantity
        products = self.db.scalars(
            select(Product).where(Product.id.in_(requested_quantities.keys())).with_for_update()
        ).all()
        products_by_id = {product.id: product for product in products}

        missing = set(requested_quantities) - set(products_by_id)
        if missing:
            raise NotFoundError("Product")

        for product_id, quantity in requested_quantities.items():
            product = products_by_id[product_id]
            if product.stock_quantity < quantity:
                raise InsufficientStockError(product.name, product.stock_quantity, quantity)

        order = Order(customer_id=payload.customer_id, total_amount=Decimal("0.00"))
        self.db.add(order)
        total = Decimal("0.00")

        for product_id, quantity in requested_quantities.items():
            product = products_by_id[product_id]
            product.stock_quantity -= quantity
            unit_price = product.price
            line_total = unit_price * quantity
            total += line_total
            order.items.append(
                OrderItem(product_id=product.id, quantity=quantity, unit_price=unit_price, line_total=line_total)
            )

        order.total_amount = total
        self.db.commit()
        return self.get_order(order.id)
