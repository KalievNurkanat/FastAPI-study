from typing import Annotated

from fastapi import Depends, HTTPException, Path
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import db_helper

from . import crud
from .schemas import Product


async def product_by_id(
        product_id: Annotated[int, Path],
        session: AsyncSession = Depends(db_helper.session_deb)
                                        ) -> Product:

        product = await crud.get_product(session=session, product_id=product_id)

        if product is not None:
                return product
        
        raise HTTPException(
                status_code=404,
                detail=f"Product {product_id} not found"
        )



