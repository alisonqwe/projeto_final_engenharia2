# app/routers/autenticacao_roteador.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import obter_sessao_banco
from app.excecoes import CredenciaisInvalidasErro
from app.schemas.autenticacao import LoginRequisicao, TokenResposta
from app.services import autenticacao_servico

roteador_autenticacao = APIRouter(tags=["Autenticação"])


@roteador_autenticacao.post("/login", response_model=TokenResposta)
def login_rota(
    dados_login: LoginRequisicao,
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF02: POST /login"""
    try:
        return autenticacao_servico.fazer_login(sessao_banco, dados_login)
    except CredenciaisInvalidasErro as erro:
        # 401 = não autenticado
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(erro))