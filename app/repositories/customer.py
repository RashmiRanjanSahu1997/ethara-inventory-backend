from app.models.customer import Customer
from app.repositories.base import BaseRepository


class CustomerRepository(BaseRepository[Customer]):
    model = Customer
    searchable_fields = (Customer.first_name, Customer.last_name, Customer.email, Customer.phone)
    sortable_fields = {"created_at", "updated_at", "first_name", "last_name", "email"}
