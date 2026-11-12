
# app/repositories/prestador_repositorio.py
from sqlalchemy.orm import Session

from app.models.prestador import Prestador


def buscar_prestador_por_email(sessao_banco: Session, email: str):
    return sessao_banco.query(Prestador).filter(Prestador.email == email).first()


def buscar_prestador_por_cpf(sessao_banco: Session, cpf: str):
    return sessao_banco.query(Prestador).filter(Prestador.cpf == cpf).first()


def buscar_prestador_por_contato(sessao_banco: Session, contato: str):
    return sessao_banco.query(Prestador).filter(Prestador.contato == contato).first()


def criar_prestador(sessao_banco: Session, novo_prestador: Prestador) -> Prestador:
    sessao_banco.add(novo_prestador)
    sessao_banco.commit()
    sessao_banco.refresh(novo_prestador)
    return novo_prestador



def buscar_prestadores_com_filtros(
    sessao_banco: Session,
    especialidade,
    bairro,
    limite: int,
    deslocamento: int,
):
    """Lista prestadores, aplicando só os filtros que foram informados."""
    consulta = sessao_banco.query(Prestador)

    if especialidade:
        # ilike = "contém o texto", sem diferenciar maiúsculas de minúsculas
        consulta = consulta.filter(Prestador.especialidade.ilike(f"%{especialidade}%"))
    if bairro:
        consulta = consulta.filter(Prestador.bairro.ilike(f"%{bairro}%"))

    return consulta.order_by(Prestador.nome).offset(deslocamento).limit(limite).all()



def buscar_prestador_por_id(sessao_banco: Session, id_prestador: int):
    return sessao_banco.query(Prestador).filter(Prestador.id == id_prestador).first()