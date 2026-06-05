import token

from fastapi import Depends, HTTPException

from model import Usuario, db
from sqlalchemy.orm import Session, sessionmaker
from jose import JWTError, jwt
from main import SECRET_KEY, ALGORITHM, oauth2_scheme

def pegar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()

def verificar_token(token: str = Depends(oauth2_scheme), session: Session = Depends(pegar_sessao)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
        usuario_id = int(dic_info.get("sub"))
    except JWTError:
        raise HTTPException(status_code=401, detail="Token de autenticação inválido")

    usuario = session.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Usuário não encontrado")
    return usuario
