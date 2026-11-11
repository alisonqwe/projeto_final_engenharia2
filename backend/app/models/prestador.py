# backend/app/models/prestador.py
# Model da tabela "prestadores" (os profissionais autônomos).

from sqlalchemy import Column, DateTime, Integer, String, Text, func

from app.database import ClasseBaseModelos


class Prestador(ClasseBaseModelos):
    __tablename__ = "prestadores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False, unique=True)
    contato = Column(String(20), nullable=False, unique=True)
    endereco = Column(String(200), nullable=True)
    bairro = Column(String(80), nullable=True)  # usado no filtro da busca
    cpf = Column(String(11), nullable=False, unique=True)
    especialidade = Column(String(80), nullable=False)  # usado no filtro da busca
    disponibilidade = Column(String(100), nullable=True)
    descricao_profissional = Column(Text, nullable=True)
    data_cadastro = Column(DateTime, server_default=func.now())