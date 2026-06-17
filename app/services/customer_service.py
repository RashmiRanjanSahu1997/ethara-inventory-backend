from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.customer import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = CustomerRepository(db)

    def list_customers(self, page: int, size: int, search: str | None, sort_by: str, sort_order: str):
        return self.repo.list(page, size, search, sort_by, sort_order)

    def get_customer(self, customer_id):
        customer = self.repo.get(customer_id)
        if not customer:
            raise NotFoundError("Customer")
        return customer

    def create_customer(self, payload: CustomerCreate):
        customer = self.repo.create(payload.model_dump())
        self.db.commit()
        return customer

    def update_customer(self, customer_id, payload: CustomerUpdate):
        customer = self.get_customer(customer_id)
        customer = self.repo.update(customer, payload.model_dump(exclude_unset=True))
        self.db.commit()
        return customer

    def delete_customer(self, customer_id) -> None:
        customer = self.get_customer(customer_id)
        self.repo.delete(customer)
        self.db.commit()
