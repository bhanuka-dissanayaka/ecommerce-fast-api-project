from fastapi import APIRouter
from models import ProductResponse, ProductUpdate, ProductCreate
from services.product_service import ProductService
from repositories.product_repository import ProductRepository

router = APIRouter(prefix="/products", tags=["Product"])

product_service = ProductService(product_repo=ProductRepository())

@router.post("/")
def create_product(product: ProductCreate) -> ProductResponse:
    return product_service.create_product(data=product)

@router.patch("/{product_id}")
def update_product(product_id: str, data: ProductUpdate):
    return product_service.update_product(product_id, data)

@router.delete("/{product_id}")
def delete_product(product_id: str):
    return product_service.delete_product(product_id=product_id)