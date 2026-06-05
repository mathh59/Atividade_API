from pydantic import BaseModel
from typing import Optional


class UsuarioSchema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool]
    admin: Optional[bool]

    class Config:
        from_attributes = True


class PedidoSchema(BaseModel):
    usuario_id: int
    carro_id: int

    class Config:
        from_attributes = True        


class LoginSchema(BaseModel):
    email: str
    senha: str

    class Config:
        from_attributes = True


class CarroPedidoSchema(BaseModel):
    carro_id: int

    class Config:
        from_attributes = True

