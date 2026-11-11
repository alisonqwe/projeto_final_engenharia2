# backend/app/models/servico.py
# Model da tabela "servicos": um pedido de um cliente a um prestador.

from sqlalchemy import Column, Date, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import ClasseBaseModelos

# Valores que o status pode ter (o banco guarda texto livre, então a API valida)
STATUS_SERVICO_VALIDOS = ("PENDENTE", "EM_ANDAMENTO", "CONCLUIDO", "CANCELADO", "RECUSADO")


class Servico(ClasseBaseModelos):
    __tablename__ = "servicos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    endereco = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=False)
    data_inicial = Column(Date, nullable=False)
    data_final = Column(Date, nullable=True)  # vazio até o serviço terminar
    status = Column(String(255), nullable=False, default="PENDENTE")

    # Chaves estrangeiras: apontam para as tabelas "clientes" e "prestadores"
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    prestador_id = Column(Integer, ForeignKey("prestadores.id"), nullable=False)

    # Atalhos para navegar: servico.cliente e servico.prestador devolvem os objetos
    cliente = relationship("Cliente")
    prestador = relationship("Prestador")