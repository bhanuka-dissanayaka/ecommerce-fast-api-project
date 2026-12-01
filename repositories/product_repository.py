from datetime import datetime
from typing import Dict, Optional
from models import ProductCreate, ProductResponse, ProductUpdate

class ProductRepository:

    def __init__(self):
        self.products: Dict[str, ProductResponse] = {}
        self.counter: int = 1

    def create(self, product_create: ProductCreate):

        product = ProductResponse(
            id=self.counter,
            name=product_create.name,
            description=product_create.description,
            price=product_create.price,
            category=product_create.category,
            sku=f"{product_create.name}-{product_create.category}-{self.counter}",
            in_stock=product_create.in_stock,
            tags=product_create.tags,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self.products[str(self.counter)] = product
        self.counter += 1

    def update(self, data: ProductUpdate, sku: int) -> Optional[ProductResponse]:

        if sku not in self.products:
            return None

        changed_val = data.model_dump(exclude_unset=True)

        updated_val : ProductResponse = self.products[str(sku)].model_copy(update=changed_val)
        return updated_val


    def get_by_id(self, product_id):
        return self.products.get(product_id)

    def delete(self, product_id) -> bool:
        if product_id not in self.products:
            return False

        del self.products[product_id]
        return True