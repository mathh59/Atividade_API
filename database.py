import os 
from pymongo import MongoClient


MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

if not MONGO_URI:
    raise RuntimeError(
        "A variável de ambiente MONGO_URI precisa estar definida para conectar ao banco de dados."
    )

client = MongoClient(MONGO_URI)

db = client["concessionaria"]

carros_collection = db["carros"]