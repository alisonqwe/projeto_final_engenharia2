# app/repositories/cliente_repositorio.py
# Repositório: único lugar que faz consultas e gravações da tabela "clientes".

from sqlalchemy.orm import Session

from app.models.cliente import Cliente


def buscar_cliente_por_email(sessao_banco: Session, email: str):
    return sessao_banco.query(Cliente).filter(Cliente.email == email).first()


def buscar_cliente_por_cpf(sessao_banco: Session, cpf: str):
    return sessao_banco.query(Cliente).filter(Cliente.cpf == cpf).first()


def buscar_cliente_por_contato(sessao_banco: Session, contato: str):
    return sessao_banco.query(Cliente).filter(Cliente.contato == contato).first()


def criar_cliente(sessao_banco: Session, novo_cliente: Cliente) -> Cliente:
    sessao_banco.add(novo_cliente)       # coloca na fila de gravação
    sessao_banco.commit()                # grava de verdade no MySQL
    sessao_banco.refresh(novo_cliente)   # recarrega para pegar o id e a data gerados
    return novo_cliente