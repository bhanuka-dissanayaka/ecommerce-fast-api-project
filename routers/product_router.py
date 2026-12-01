from fastapi import APIRouter
from models import ProductResponse, ProductUpdate, ProductCreate
from services.product_service import ProductService
from repositories.product_repository import ProductRepository

router = APIRouter(prefix="/products", tags=["Product"])

product_service = ProductService(product_repo=ProductRepository())

@router.post("/")
def create_product(product: ProductCreate) -> ProductResponse:
    return product_service.create_product(data=product)