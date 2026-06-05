from model import Base, db

# Cria todas as tabelas definidas no model.py
Base.metadata.create_all(bind=db)

print("Banco de dados criado com sucesso!")