from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from core.models import Product
from users.schemas import UserSchema

from .schemas import ProductUpdate


async def get_products(
        session: AsyncSession
        ) -> list[Product]:
    stmt = select(Product).order_by(Product.id)
    result: Result = await session.execute(stmt)
    products = result.scalars().all()
    return products


async def get_product(
    session: AsyncSession, product_id: int
    )-> Product | None:
    return await session.get(Product, product_id)


async def get_products_with_orders(
    session: AsyncSession
    ) -> list[Product]:
    stmt = (
        select(Product).
        options(selectinload(Product.orders),
        )
        .order_by(Product.id)
    )
    product = await session.scalars(stmt)
    return list(product)


async def create_product(
        session: AsyncSession,
        product: Product,
        # auth_user: UserSchema 
        ) -> Product:
    # if not auth_user:
    #     raise HTTPException(
    #         status_code=401,
    #         detail="Not authorized user"
    #     )
    product_in = Product(**product.model_dump())
    session.add(product_in)
    await session.commit()
    #  await session.refresh(product)
    return product
     

async def update_product(session: AsyncSession,
                         product: Product, 
                         product_update: ProductUpdate, 
                         partial: bool = False
                         ) -> Product:
    for key, value in product_update.model_dump(exclude_unset=partial).items():
        setattr(product, key, value)
    await session.commit()
    return product


async def delete_product(
        session: AsyncSession,
        product: Product
) -> None:
    await session.delete(product)
    await session.commit()






