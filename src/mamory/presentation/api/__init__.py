from fastapi import APIRouter

from mamory.presentation.api.hooks import router as hooks_router

router = APIRouter(prefix="/api")

router.include_router(hooks_router)
