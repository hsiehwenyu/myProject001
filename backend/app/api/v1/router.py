from fastapi import APIRouter

api_router = APIRouter()

# 在這裡匯入並掛載各功能模組的路由，例如：
# from app.api.v1.endpoints import items
# api_router.include_router(items.router, prefix="/items", tags=["items"])
