from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from api_v1.demo_auth.demo_jwt_auth import get_current_auth_user
from api_v1.products import crud
from api_v1.products.dependencies import product_by_id
from api_v1.products.schemas import Product, ProductBasic, ProductCreate, ProductUpdate
from core.models import db_helper
from users.schemas import UserSchema

router = APIRouter(tags=["Products"])


@router.get("/", response_model=list[Product])
async def get_products(
    session: Annotated = Depends(db_helper.session_deb)
    ) -> list[Product]:
    return await crud.get_products(session=session)


@router.get("/with-orders", response_model=list[ProductBasic])
async def get_products_with_orders(
    session: AsyncSession = Depends(db_helper.session_deb)
) -> list[ProductBasic]:
    return await crud.get_products_with_orders(session=session)


@router.post("/", response_model=ProductCreate)
async def create_product(product: ProductCreate, 
                        #  auth_user: UserSchema = Depends(get_current_auth_user),
                         session: Annotated = Depends(db_helper.session_deb)
                        ) -> Product:
    return await crud.create_product(session=session, product=product)


@router.get("/{product_id}", response_model=Product)
async def get_product(product_id: int, 
                      session: Annotated = Depends(db_helper.session_deb)
                    ):
    product = await crud.get_product(session=session, product_id=product_id)
    if product is not None:
        return product
    raise HTTPException(
        status_code=404
    )


@router.put("/{product_id}")
async def update_product(
    product_update: ProductUpdate,
    product: Product = Depends(product_by_id),
    session: AsyncSession = Depends(db_helper.session_deb)
):
    return await crud.update_product(
        session=session,
        product=product,
        product_update=product_update
    )


@router.patch("/{product_id}")
async def update_product_partial(
    product_update: ProductUpdate,
    product: Product = Depends(product_by_id),
    session: AsyncSession = Depends(db_helper.session_deb)
):
    return await crud.update_product(
        session=session,
        product=product,
        product_update=product_update,
        partial=True
    )


@router.delete("{/product_id}", status_code=404)
async def delete_prodcut(
    product: Product = Depends(product_by_id),
    session: AsyncSession = Depends(db_helper.session_deb)
) -> None:
    await crud.delete_product(session=session, product=product)



