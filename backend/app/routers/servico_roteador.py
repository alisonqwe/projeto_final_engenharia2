# app/routers/servico_roteador.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import obter_sessao_banco
from app.dependencias import exigir_cliente
from app.excecoes import RecursoNaoEncontradoErro, RegraDeNegocioErro
from app.schemas.servico import ServicoResposta, ServicoSolicitacao
from app.services import servico_servico

roteador_servicos = APIRouter(prefix="/servicos", tags=["Serviços"])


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