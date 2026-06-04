from fastapi import APIRouter, Depends
from typing import List
from bson import ObjectId
from dependencias import pegar_sessao
from model import Pedido
from sqlalchemy.orm import Session
from schemas import PedidoSchema

order_router = APIRouter(prefix="/orders", tags=["pedidos"])


@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario_id=pedido_schema.usuario_id, carro_id=pedido_schema.carro_id)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": f"Pedido criado com sucesso. Id do pedido: {novo_pedido.id}"}