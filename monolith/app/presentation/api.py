from dataclasses import asdict
from typing import List

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field, condecimal

from monolith.app.application.use_cases import (
    CreateProduct,
    CreateProductInput,
    ListProducts,
)
from monolith.app.domain.models import ValidationError
from monolith.app.infrastructure.db import init_db
from monolith.app.infrastructure.repositories import SqlAlchemyProductRepository

app = FastAPI(title="Layered Monolith API")


class ProductCreateDTO(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: condecimal(gt=0)  # type: ignore[valid-type]


class ProductDTO(BaseModel):
    id: int
    name: str
    price: float


async def get_repo() -> SqlAlchemyProductRepository:
    return SqlAlchemyProductRepository()


async def get_create_product_uc(
    repo: SqlAlchemyProductRepository = Depends(get_repo),
) -> CreateProduct:
    return CreateProduct(repo)


async def get_list_products_uc(
    repo: SqlAlchemyProductRepository = Depends(get_repo),
) -> ListProducts:
    return ListProducts(repo)


@app.on_event("startup")
async def on_startup() -> None:
    await init_db()


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.get("/products", response_model=List[ProductDTO])
async def list_products(
    uc: ListProducts = Depends(get_list_products_uc),
) -> List[ProductDTO]:
    products = await uc.execute()
    return [ProductDTO(**asdict(p)) for p in products]


@app.post(
    "/products",
    status_code=status.HTTP_201_CREATED,
    response_model=ProductDTO,
)
async def create_product(
    body: ProductCreateDTO,
    uc: CreateProduct = Depends(get_create_product_uc),
) -> ProductDTO:
    try:
        product = await uc.execute(
            CreateProductInput(name=body.name, price=float(body.price))
        )
    except ValidationError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc
    return ProductDTO(**asdict(product))

