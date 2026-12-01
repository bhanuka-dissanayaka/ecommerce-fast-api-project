from typing import Optional

from repositories.product_repository import ProductRepository
from models import ProductCreate, ProductUpdate, ProductResponse

class ProductService:

    def __init__(self, product_repo: ProductRepository):

        self.repo: ProductRepository = product_repo

    def create_product(self, data: ProductCreate) -> ProductResponse:
        return self.repo.create(data)

    def update_product(self, product_id, data: ProductUpdate) -> Optional[ProductResponse]:
        return self.repo.update(data=data, sku=product_id)

    def delete_product(self, product_id) -> bool:
        return self.repo.delete(product_id)