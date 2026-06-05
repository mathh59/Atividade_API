from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base

db = create_engine("sqlite:///banco.db")

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(50))
    email = Column("email", String(100), unique=True, nullable=False)
    senha = Column("senha", String(100))
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

class Carro(Base):
    __tablename__ = "carros"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    marca = Column("marca", String(50))
    modelo = Column("modelo", String(50))
    ano = Column("ano", Integer)
    cor = Column("cor", String(20))
    preco = Column("preco", Float)
    imagem = Column("imagem", String(255))
    vendido = Column("vendido", Boolean, default=False)

    def __init__(self, marca, modelo, ano, cor, preco, imagem=None):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.preco = preco
        self.imagem = imagem

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String(20), default="PENDENTE")
    usuario_id = Column("usuario_id", Integer, ForeignKey("usuarios.id"))
    preco_total = Column("preco_total", Float)
    carro_id = Column("carro_id", Integer, ForeignKey("carros.id"))

    def __init__(self, usuario_id, carro_id, status="PENDENTE", preco_total=0.0):
        self.usuario_id = usuario_id
        self.status = status
        self.carro_id = carro_id
        self.preco_total = preco_total

    def calcular_preco(self, preco):
        self.preco_total += preco


class CarroPedido(Base):
    __tablename__ = "carros_pedido"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    pedido_id = Column("pedido_id", Integer, ForeignKey("pedidos.id"))
    carro_id = Column("carro_id", Integer, ForeignKey("carros.id"))
    marca = Column("marca", String(50))
    modelo = Column("modelo", String(50))
    ano = Column("ano", Integer)
    cor = Column("cor", String(20))
    preco = Column("preco", Float)

    def __init__(self, pedido_id, carro_id, marca, modelo, ano, cor, preco):
        self.pedido_id = pedido_id
        self.carro_id = carro_id
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.preco = preco

