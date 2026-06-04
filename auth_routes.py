from fastapi import APIRouter, Depends, HTTPException
from model import Usuario
from dependencias import pegar_sessao
from main import bcrypt_context
from schemas import LoginSchema, UsuarioSchema
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth", tags=["autenticação"])


def criar_token(usuario_id: str):
    token = f"token_de_exemplo{usuario_id}"
    return token


@auth_router.put("/login")
async def login():
    """Endpoint de login (simulado)"""
    return {"message": "Login bem-sucedido"}


@auth_router.post("/criar_usuario")
async def criar_usuario(usuario_schema: UsuarioSchema, session: Session = Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Email de usuario já cadastrado")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"message": f"Usuário criado com sucesso {usuario_schema.email}"}
    

@auth_router.post("/login")
async def login(login_schema: LoginSchema, session: Session = Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email == login_schema.email).first()
    if not usuario:
        raise HTTPException(status_code=400, detail="Email ou senha inválidos")
    else:
        access_token = criar_token(usuario.id)
    return {"access_token": access_token, "token_type": "bearer"}

