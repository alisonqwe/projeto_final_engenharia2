

from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import ClasseBaseModelos


class Cliente(ClasseBaseModelos):
   
    __tablename__ = "clientes"

 
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False, unique=True)
    contato = Column(String(20), nullable=False, unique=True)
    endereco = Column(String(200), nullable=True)  # opcional
    cpf = Column(String(11), nullable=False, unique=True)


    data_cadastro = Column(DateTime, server_default=func.now())