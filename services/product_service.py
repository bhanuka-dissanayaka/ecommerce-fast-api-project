from repositories.product_repository import ProductRepository
from models import ProductCreate, ProductUpdate, ProductResponse

class ProductService:

    def __init__(self, product_repo: ProductRepository):

        self.repo: ProductRepository = product_repo

    def create_product(self, data: ProductCreate) -> ProductResponse:
        return self.repo.create(data)