# backend/app/models/cliente.py
# Model = classe Python que representa a tabela "clientes" do banco.

from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import ClasseBaseModelos


class Cliente(ClasseBaseModelos):
    # Nome exato da tabela no MySQL
    __tablename__ = "clientes"

    # Cada atributo abaixo é uma coluna da tabela.
    # Column(tipo, opções): nullable=False significa "obrigatório" (NN)
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False, unique=True)
    contato = Column(String(20), nullable=False, unique=True)
    endereco = Column(String(200), nullable=True)  # opcional
    cpf = Column(String(11), nullable=False, unique=True)

    # server_default: quem preenche a data é o próprio MySQL, na hora do cadastro
    data_cadastro = Column(DateTime, server_default=func.now())