from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.product import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = ProductRepository(db)

    def list_products(self, page: int, size: int, search: str | None, sort_by: str, sort_order: str):
        return self.repo.list(page, size, search, sort_by, sort_order)

    def get_product(self, product_id):
        product = self.repo.get(product_id)
        if not product:
            raise NotFoundError("Product")
        return product

    def create_product(self, payload: ProductCreate):
        product = self.repo.create(payload.model_dump())
        self.db.commit()
        return product

    def update_product(self, product_id, payload: ProductUpdate):
        product = self.get_product(product_id)
        product = self.repo.update(product, payload.model_dump(exclude_unset=True))
        self.db.commit()
        return product

    def delete_product(self, product_id) -> None:
        product = self.get_product(product_id)
        self.repo.delete(product)
        self.db.commit()
