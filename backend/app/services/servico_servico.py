# app/services/servico_servico.py
from datetime import date

from sqlalchemy.orm import Session

from app.excecoes import (
    AcessoNegadoErro,
    ConflitoDeDadosErro,
    RecursoNaoEncontradoErro,
    RegraDeNegocioErro,
)
from app.models.servico import Servico
from app.repositories import prestador_repositorio, servico_repositorio
from app.schemas.servico import ServicoSolicitacao


def listar_servicos_usuario(sessao_banco: Session, id_usuario: int, tipo_usuario: str) -> list[Servico]:
    """Lista somente os serviços associados ao usuário autenticado."""
    if tipo_usuario == "CLIENTE":
        return servico_repositorio.buscar_servicos_do_cliente(sessao_banco, id_usuario)
    if tipo_usuario == "PRESTADOR":
        return servico_repositorio.buscar_servicos_do_prestador(sessao_banco, id_usuario)
    raise AcessoNegadoErro("Apenas clientes e prestadores podem consultar serviços.")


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



def responder_solicitacao(sessao_banco: Session, id_prestador: int, id_servico: int, decisao: str) -> Servico:
    """RF07: o prestador aceita ou recusa um serviço pendente."""
    servico_encontrado = servico_repositorio.buscar_servico_por_id(sessao_banco, id_servico)
    if servico_encontrado is None:
        raise RecursoNaoEncontradoErro("Serviço não encontrado.")

    # O serviço precisa ter sido pedido a ESTE prestador (id vem do token)
    if servico_encontrado.prestador_id != id_prestador:
        raise AcessoNegadoErro("Este serviço não foi solicitado a você.")

    # Só dá para responder uma vez: depois disso o status deixa de ser PENDENTE
    if servico_encontrado.status != "PENDENTE":
        raise ConflitoDeDadosErro("Este serviço já foi respondido.")

    servico_encontrado.status = "EM_ANDAMENTO" if decisao == "ACEITAR" else "RECUSADO"
    return servico_repositorio.salvar_servico(sessao_banco, servico_encontrado)