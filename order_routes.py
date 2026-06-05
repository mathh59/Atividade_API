from fastapi import APIRouter, Depends, HTTPException
from typing import List
from bson import ObjectId
from dependencias import pegar_sessao, verificar_token
from model import Pedido, Usuario, Carro, CarroPedido
from sqlalchemy.orm import Session
from schemas import PedidoSchema, CarroPedidoSchema

order_router = APIRouter(prefix="/orders", tags=["pedidos"],dependencies=[Depends(verificar_token)])



@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    if not usuario.admin:
        raise HTTPException(status_code=403, detail="Apenas administradores podem criar pedidos")
    
    novo_pedido = Pedido(usuario_id=pedido_schema.usuario_id, carro_id=pedido_schema.carro_id)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": f"Pedido criado com sucesso. Id do pedido: {novo_pedido.id}"}


@order_router.post("/pedido/cancelar/{pedido_id}")
async def cancelar_pedido(pedido_id: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    
    if not usuario.admin and pedido.usuario_id != usuario.id:
        raise HTTPException(status_code=401, detail="Você não tem permissão para cancelar este pedido")
    pedido.status = "CANCELADO"
    session.commit()
    return {
        "mensagem": f"Pedido numero: {pedido.id} cancelado com sucesso",
        #Fato curioso: A conexao com o banco se encerra no commit, entao o "pedido": pedido,
        #nao funcionava porque os dados nao chegavam, resolvi isso puchando novamente os dados do pedido no pedido.id.
        "pedido": pedido
    }


@order_router.get("/listar",)     
async def listar_pedidos(session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    if usuario.admin == False:
        raise HTTPException(status_code=403, detail="Voce nao tem permissao para fazer essa acao")
    else:
        pedidos = session.query(Pedido).all()
        return {
            "pedidos": pedidos
        }
    





   