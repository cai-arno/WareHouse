"""
v1 路由汇总
"""
from fastapi import APIRouter
from app.api.v1.auth import router as auth_router
from app.api.v1.questions import router as questions_router
from app.api.v1.practice import router as practice_router
from app.api.v1.achievements import router as achievements_router
from app.api.v1.pets import router as pets_router
from app.api.v1.ability import router as ability_router
from app.api.v1.notes import router as notes_router

router = APIRouter()
router.include_router(auth_router)
router.include_router(questions_router)
router.include_router(practice_router)
router.include_router(achievements_router)
router.include_router(pets_router)
router.include_router(ability_router)
router.include_router(notes_router)
