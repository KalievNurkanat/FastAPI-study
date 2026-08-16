from fastapi import APIRouter

from api_v1.demo_auth.demo_jwt_auth import router as demo_jwt_router
from api_v1.demo_auth.views import router as auth_router
from api_v1.orders.views import router as orders_router
from api_v1.products.views import router as products_router

router = APIRouter()
router.include_router(router=products_router, prefix="/products")
router.include_router(router=orders_router, prefix="/orders")
router.include_router(router=auth_router)
router.include_router(router=demo_jwt_router)
