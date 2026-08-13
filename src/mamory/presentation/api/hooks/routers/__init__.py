from fastapi import APIRouter

from mamory.presentation.api.hooks.routers.claude import router as claude_router

router = APIRouter(prefix="/hooks", tags=["Hooks"])

router.include_router(claude_router)
