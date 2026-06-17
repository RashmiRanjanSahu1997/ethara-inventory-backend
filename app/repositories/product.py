from app.models.product import Product
from app.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product]):
    model = Product
    searchable_fields = (Product.sku, Product.name, Product.description)
    sortable_fields = {"created_at", "updated_at", "sku", "name", "price", "stock_quantity"}
