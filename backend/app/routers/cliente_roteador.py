# app/routers/cliente_roteador.py
# Rotas HTTP do cliente. Só recebe, chama o serviço e traduz erros para HTTP.

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import obter_sessao_banco
from app.excecoes import ConflitoDeDadosErro
from app.schemas.cliente import ClienteCadastro, ClienteResposta
from app.services import cliente_servico

roteador_clientes = APIRouter(prefix="/clientes", tags=["Clientes"])


@roteador_clientes.post("", response_model=ClienteResposta, status_code=status.HTTP_201_CREATED)
def cadastrar_cliente_rota(
    dados_cadastro: ClienteCadastro,
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF01: POST /clientes"""
    try:
        return cliente_servico.cadastrar_cliente(sessao_banco, dados_cadastro)
    except ConflitoDeDadosErro as erro:
        # 409 = conflito: o recurso já existe
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(erro))