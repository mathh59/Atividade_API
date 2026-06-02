from fastapi import FastAPI, HTTPException
from typing import List

from database import carros_collection
from model import Carro, CarroResponse, CarroUpdate
from bson import ObjectId, errors

app = FastAPI(title="API Venda de Carros")

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

