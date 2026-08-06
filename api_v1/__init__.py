from fastapi import APIRouter

from .demo_auth.demo_jwt_auth import router as demo_jwt_router
from .demo_auth.views import router as auth_router
from .products.views import router as products_router

router = APIRouter()
router.include_router(router=products_router, prefix="/products")
router.include_router(router=auth_router)
router.include_router(router=demo_jwt_router)