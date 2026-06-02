from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])

@auth_router.put("/login")
async def login():
    """Endpoint de login (simulado)"""
    return {"message": "Login bem-sucedido"}

