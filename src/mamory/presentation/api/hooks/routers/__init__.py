from fastapi import APIRouter

from mamory.presentation.api.hooks.routers.claude import router as claude_router
from mamory.presentation.api.hooks.routers.codex import router as codex_router

router = APIRouter(prefix="/hooks", tags=["Hooks"])

router.include_router(claude_router)
router.include_router(codex_router)
