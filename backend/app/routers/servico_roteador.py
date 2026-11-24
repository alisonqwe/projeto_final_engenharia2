# app/routers/servico_roteador.py
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import obter_sessao_banco
from app.dependencias import exigir_cliente, exigir_prestador, obter_usuario_logado
from app.excecoes import (
    AcessoNegadoErro,
    ConflitoDeDadosErro,
    RecursoNaoEncontradoErro,
    RegraDeNegocioErro,
)
from app.schemas.servico import ServicoDecisao, ServicoResposta, ServicoSolicitacao
from app.services import servico_servico

roteador_servicos = APIRouter(prefix="/servicos", tags=["Serviços"])


@roteador_servicos.get("", response_model=List[ServicoResposta])
def listar_servicos_rota(
    usuario_logado: dict = Depends(obter_usuario_logado),
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """Lista os serviços do cliente ou prestador autenticado."""
    try:
        return servico_servico.listar_servicos_usuario(
            sessao_banco, usuario_logado["id"], usuario_logado["tipo"]
        )
    except AcessoNegadoErro as erro:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(erro))


@roteador_servicos.post("", response_model=ServicoResposta, status_code=status.HTTP_201_CREATED)
def solicitar_servico_rota(
    dados_solicitacao: ServicoSolicitacao,
    usuario_logado: dict = Depends(exigir_cliente),     # só cliente logado entra
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF06: POST /servicos"""
    try:
        return servico_servico.solicitar_servico(sessao_banco, usuario_logado["id"], dados_solicitacao)
    except RecursoNaoEncontradoErro as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))
    except RegraDeNegocioErro as erro:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(erro))


@roteador_servicos.patch("/{servico_id}/resposta", response_model=ServicoResposta)
def responder_solicitacao_rota(
    servico_id: int,
    dados_decisao: ServicoDecisao,
    usuario_logado: dict = Depends(exigir_prestador),    # só prestador logado entra
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF07: PATCH /servicos/{id}/resposta"""
    try:
        return servico_servico.responder_solicitacao(
            sessao_banco, usuario_logado["id"], servico_id, dados_decisao.decisao
        )
    except RecursoNaoEncontradoErro as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))
    except AcessoNegadoErro as erro:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(erro))
    except ConflitoDeDadosErro as erro:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(erro))