from fastapi import APIRouter, HTTPException
from typing import List
from bson import ObjectId, errors

from database import carros_collection
from model import Carro, CarroResponse, CarroUpdate

order_router = APIRouter(prefix="/orders", tags=["pedidos"])


async def _format_carro(carro: dict) -> dict:
    return {
        "id": str(carro["_id"]),
        "marca": carro["marca"],
        "modelo": carro["modelo"],
        "ano": carro["ano"],
        "cor": carro["cor"],
        "preco": carro["preco"],
        "vendido": carro.get("vendido", False),
    }


async def _parse_object_id(id: str) -> ObjectId:
    try:
        return ObjectId(id)
    except (errors.InvalidId, TypeError):
        raise HTTPException(status_code=400, detail="ID inválido")


@order_router.post("/carros", response_model=CarroResponse, status_code=201)
async def cadastrar_carro(carro: Carro):
    resultado = carros_collection.insert_one(carro.dict())
    return {"id": str(resultado.inserted_id), **carro.dict()}


@order_router.get("/carros", response_model=List[CarroResponse])
async def listar_carros():
    return [await _format_carro(carro) for carro in carros_collection.find()]


@order_router.get("/carros/{id}", response_model=CarroResponse)
async def buscar_carro(id: str):
    object_id = await _parse_object_id(id)
    carro = carros_collection.find_one({"_id": object_id})
    if not carro:
        raise HTTPException(status_code=404, detail="Carro não encontrado")
    return await _format_carro(carro)

@order_router.put("/carros/{id}", response_model=CarroResponse)
async def atualizar_carro(id: str, carro: CarroUpdate):
    object_id = await _parse_object_id(id)
    update_data = carro.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="Nenhum campo fornecido para atualização")

    resultado = carros_collection.update_one({"_id": object_id}, {"$set": update_data})
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    carro_atualizado = carros_collection.find_one({"_id": object_id})
    return await _format_carro(carro_atualizado)


@order_router.delete("/carros/{id}")
async def excluir_carro(id: str):

    carros_collection.delete_one(
        {"_id": ObjectId(id)}
    )

    return {"mensagem": "Carro removido"}