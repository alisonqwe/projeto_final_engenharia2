# app/routers/prestador_roteador.py
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import obter_sessao_banco
from app.excecoes import ConflitoDeDadosErro
from app.schemas.prestador import PrestadorBusca, PrestadorCadastro, PrestadorResposta
from app.services import prestador_servico
roteador_prestadores = APIRouter(prefix="/prestadores", tags=["Prestadores"])


@roteador_prestadores.post("", response_model=PrestadorResposta, status_code=status.HTTP_201_CREATED)
def cadastrar_prestador_rota(
    dados_cadastro: PrestadorCadastro,
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF01: POST /prestadores"""
    try:
        return prestador_servico.cadastrar_prestador(sessao_banco, dados_cadastro)
    except ConflitoDeDadosErro as erro:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(erro))



@roteador_prestadores.get("", response_model=List[PrestadorBusca])
def buscar_prestadores_rota(
    especialidade: Optional[str] = Query(default=None, max_length=80),
    bairro: Optional[str] = Query(default=None, max_length=80),
    pagina: int = Query(default=1, ge=1),            # ge=1: a página mínima é 1
    limite: int = Query(default=20, ge=1, le=50),    # no máximo 50 por vez
    sessao_banco: Session = Depends(obter_sessao_banco),
):
    """RF04: GET /prestadores?especialidade=...&bairro=..."""
    return prestador_servico.buscar_prestadores(sessao_banco, especialidade, bairro, pagina, limite)