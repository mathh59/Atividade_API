from fastapi import APIRouter, Depends, HTTPException
from typing import List
from dependencias import pegar_sessao, verificar_token
from model import Pedido, Usuario, Carro, CarroPedido
from sqlalchemy.orm import Session
from schemas import CarroSchema, CarroPedidoSchema

car_router = APIRouter(prefix="/carros", tags=["carros"])


def carro_to_dict(carro: Carro):
    return {
        "id": carro.id,
        "marca": carro.marca,
        "modelo": carro.modelo,
        "ano": carro.ano,
        "cor": carro.cor,
        "preco": carro.preco,
        "imagem": carro.imagem,
        "vendido": carro.vendido,
    }


@car_router.post("/carro")
async def criar_carro(carro_schema: CarroSchema, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):

    if not usuario.admin:
        raise HTTPException(
            status_code=403,
            detail="Apenas administradores podem cadastrar carros."
        )

    novo_carro = Carro(
        marca=carro_schema.marca,
        modelo=carro_schema.modelo,
        ano=carro_schema.ano,
        cor=carro_schema.cor,
        preco=carro_schema.preco,
        imagem=carro_schema.imagem
    )

    session.add(novo_carro)
    session.commit()
    session.refresh(novo_carro)

    return {
        "mensagem": "Carro cadastrado com sucesso.",
        "carro": carro_to_dict(novo_carro)
    }


@car_router.get("/listar", response_model=list[CarroSchema])
def listar_carros(session: Session = Depends(pegar_sessao)):
    return session.query(Carro).all()


@car_router.post("/pedido/adicionar_carro_pedido/{pedido_id}")
async def adicionar_carro_pedido(pedido_id: int, carro_pedido_schema: CarroPedidoSchema, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not pedido.usuario_id == usuario.id and not usuario.admin == True:
        raise HTTPException(status_code=401, detail="Você não tem permissão para fazer essa ação")
    
    carro = session.query(Carro).filter(Carro.id == carro_pedido_schema.carro_id).first()
    if not carro:
        raise HTTPException(status_code=400, detail="Carro não encontrado")
    
    carro_pedido = CarroPedido(pedido_id, carro_id=carro.id, marca=carro.marca, modelo=carro.modelo, ano=carro.ano, cor=carro.cor, preco=carro.preco)
    session.add(carro_pedido)
    pedido.calcular_preco(carro.preco)
    session.commit()
    return {
    "mensagem": f"Carro adicionado ao pedido: {pedido_id} com sucesso",
    "carro_pedido": {"id": carro_pedido.id,"pedido_id": carro_pedido.pedido_id,"carro_id": carro_pedido.carro_id,"marca": carro_pedido.marca,"modelo": carro_pedido.modelo,"ano": carro_pedido.ano,"cor": carro_pedido.cor,"preco": carro_pedido.preco,}}

@car_router.delete("/deletar_carro/{carro_id}")
async def deletar_carro(carro_id: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    carro = session.query(Carro).filter(Carro.id == carro_id).first()
    if not carro:
        raise HTTPException(status_code=400, detail="Carro não encontrado")
    if not usuario.admin:
        raise HTTPException(status_code=403, detail="Apenas administradores podem deletar carros.")

    session.delete(carro)
    session.commit()
    return {"mensagem": f"Carro {carro_id} deletado com sucesso"}