from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from api_v1.orders.schemas import OrderCreate
from core.models.association import OrderProduct
from core.models.orders import Order
from core.models.products import Product


async def get_orders(
        session: AsyncSession
        ) -> list[Order]:
    stmt = select(Order).order_by(Order.id)
    result: Result = await session.execute(stmt)
    orders = result.scalars().all()
    return orders


async def get_order(
    session: AsyncSession, order_id: int
    )-> Order | None:
    return await session.get(Order, order_id)


async def create_order(session: AsyncSession,
                       order_in: OrderCreate
        ) -> OrderCreate:
    order = Order(
    promocode=order_in.promocode,
    created_at=order_in.created_at
    )
    session.add(order)
    for item in order_in.product_details:
        product = await session.get(Product, item.product.id)
        if product is None:
            raise HTTPException(
                status_code=404,
                detail=f"Product {item.id} not found"
            )
        order.product_details.append(
                OrderProduct(
                    product=product,
                    count=item.count,
                )
            )
    await session.commit()
    await session.refresh(order)
    stmt = (
        select(Order)
        .where(Order.id == order.id)
        .options(
            selectinload(Order.product_details)
            .selectinload(OrderProduct.product)
        )
    )
    order = await session.scalar(stmt)

    return order


async def get_orders_with_products(
        session: AsyncSession
        ) -> list[Order]:
    stmt = (
        select(Order)
        .options(
            selectinload(Order.products),
        )
        .order_by(Order.id)
    )
    orders = await session.scalars(stmt)

    return list(orders)


async def get_orders_from_association(
        session: AsyncSession
        ) -> list[Order]:
    stmt = (
        select(Order).
        options(selectinload(Order.product_details).joinedload(OrderProduct.product),)
        .order_by(Order.id)
    )
    orders = await session.scalars(stmt)
    return list(orders)


