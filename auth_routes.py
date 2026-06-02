from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])

@auth_router.post("/login")
async def login():
    return {"message": "Login bem-sucedido"}

