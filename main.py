from typing import List

from bson import ObjectId, errors
from fastapi import FastAPI, HTTPException

from database import carros_collection
from model import Carro, CarroResponse, CarroUpdate

app = FastAPI(title="API Venda de Carros")


def _format_carro(carro: dict) -> dict:
    return {
        "id": str(carro["_id"]),
        "marca": carro["marca"],
        "modelo": carro["modelo"],
        "ano": carro["ano"],
        "cor": carro["cor"],
        "preco": carro["preco"],
        "vendido": carro.get("vendido", False),
    }


def _parse_object_id(id: str) -> ObjectId:
    try:
        return ObjectId(id)
    except (errors.InvalidId, TypeError):
        raise HTTPException(status_code=400, detail="ID inválido")


@app.get("/", response_model=dict)
def home():
    return {"mensagem": "API de Venda de Carros"}

@app.post("/carros", response_model=CarroResponse, status_code=201)
def cadastrar_carro(carro: Carro):
    resultado = carros_collection.insert_one(carro.dict())
    return {"id": str(resultado.inserted_id), **carro.dict()}


@app.get("/carros", response_model=List[CarroResponse])
def listar_carros():
    return [_format_carro(carro) for carro in carros_collection.find()]


@app.get("/carros/{id}", response_model=CarroResponse)
def buscar_carro(id: str):
    object_id = _parse_object_id(id)
    carro = carros_collection.find_one({"_id": object_id})
    if not carro:
        raise HTTPException(status_code=404, detail="Carro não encontrado")
    return _format_carro(carro)

@app.put("/carros/{id}", response_model=CarroResponse)
def atualizar_carro(id: str, carro: CarroUpdate):
    object_id = _parse_object_id(id)
    update_data = carro.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="Nenhum campo fornecido para atualização")

    resultado = carros_collection.update_one({"_id": object_id}, {"$set": update_data})
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    carro_atualizado = carros_collection.find_one({"_id": object_id})
    return _format_carro(carro_atualizado)


@app.delete("/carros/{id}")
def excluir_carro(id: str):

    carros_collection.delete_one(
        {"_id": ObjectId(id)}
    )

    return {"mensagem": "Carro removido"}