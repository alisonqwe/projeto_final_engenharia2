# app/repositories/servico_repositorio.py
from sqlalchemy.orm import Session

from app.models.servico import Servico


def criar_servico(sessao_banco: Session, novo_servico: Servico) -> Servico:
    sessao_banco.add(novo_servico)
    sessao_banco.commit()
    sessao_banco.refresh(novo_servico)
    return novo_servico