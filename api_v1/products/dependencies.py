from typing import Annotated
from fastapi import Path, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from . import crud
from .schemas import Product
from core.models import db_helper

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



