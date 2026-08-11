from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from api_v1.orders import crud
from api_v1.orders.schemas import Order, OrderCreate, OrderRead
from core.models import db_helper

router = APIRouter(tags=["Orders"])

@router.get("/", response_model=list[Order])
async def get_orders(
    session: Annotated = Depends(db_helper.session_deb)
) -> list[Order]:
    return await crud.get_orders(session=session)


@router.get("/with-products", response_model=list[OrderRead])
async def get_orders_with_products(
    session: Annotated = Depends(db_helper.session_deb)
) -> list[OrderRead]:
    return await crud.get_orders_with_products(session=session)


@router.get("/{order_id}", response_model=Order)
async def get_order(order_id: int, 
                      session: Annotated = Depends(db_helper.session_deb)
                    ) -> Order:
    order = await crud.get_order(session=session, order_id=order_id)
    if order is not None:
        return order
    raise HTTPException(
        status_code=404
    )


@router.post("/", response_model=OrderCreate)
async def create_order(
    order_in: OrderCreate,
    session: Annotated = Depends(db_helper.session_deb),
 ) -> OrderCreate:
    return await crud.create_order(order_in=order_in, session=session)


