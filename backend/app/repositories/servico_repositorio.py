# app/repositories/servico_repositorio.py
from sqlalchemy.orm import Session

from app.models.servico import Servico


def criar_servico(sessao_banco: Session, novo_servico: Servico) -> Servico:
    sessao_banco.add(novo_servico)
    sessao_banco.commit()
    sessao_banco.refresh(novo_servico)
    return novo_servico


def buscar_servico_por_id(sessao_banco: Session, id_servico: int):
    return sessao_banco.query(Servico).filter(Servico.id == id_servico).first()


def salvar_servico(sessao_banco: Session, servico_alterado: Servico) -> Servico:
    """Grava as alterações feitas em um serviço que já existe."""
    sessao_banco.commit()
    sessao_banco.refresh(servico_alterado)
    return servico_alterado