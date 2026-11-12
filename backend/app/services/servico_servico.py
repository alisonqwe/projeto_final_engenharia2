# app/services/servico_servico.py
from datetime import date

from sqlalchemy.orm import Session

from app.excecoes import RecursoNaoEncontradoErro, RegraDeNegocioErro
from app.models.servico import Servico
from app.repositories import prestador_repositorio, servico_repositorio
from app.schemas.servico import ServicoSolicitacao


def solicitar_servico(sessao_banco: Session, id_cliente: int, dados_solicitacao: ServicoSolicitacao) -> Servico:
    """RF06: o cliente solicita um serviço a um prestador."""
    if dados_solicitacao.data_inicial < date.today():
        raise RegraDeNegocioErro("A data inicial não pode estar no passado.")

    prestador_encontrado = prestador_repositorio.buscar_prestador_por_id(
        sessao_banco, dados_solicitacao.prestador_id
    )
    if prestador_encontrado is None:
        raise RecursoNaoEncontradoErro("Prestador não encontrado.")

    novo_servico = Servico(
        cliente_id=id_cliente,                      # vem do token, não do corpo
        prestador_id=dados_solicitacao.prestador_id,
        nome=dados_solicitacao.nome,
        endereco=dados_solicitacao.endereco,
        descricao=dados_solicitacao.descricao,
        data_inicial=dados_solicitacao.data_inicial,
        status="PENDENTE",                          # todo serviço nasce pendente
    )
    return servico_repositorio.criar_servico(sessao_banco, novo_servico)