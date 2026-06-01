from typing import Optional

from pydantic import BaseModel


class Carro(BaseModel):
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: float
    vendido: bool = False


class CarroUpdate(BaseModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    ano: Optional[int] = None
    cor: Optional[str] = None
    preco: Optional[float] = None
    vendido: Optional[bool] = None


class CarroResponse(BaseModel):
    id: str
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: float
    vendido: bool = False