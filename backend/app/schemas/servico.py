# app/schemas/servico.py
from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class ServicoSolicitacao(BaseModel):
    """O que o cliente envia. Repare: NÃO tem cliente_id, ele vem do token."""
    prestador_id: int = Field(gt=0)
    nome: str = Field(min_length=3, max_length=100)
    endereco: str = Field(min_length=5, max_length=200)
    descricao: str = Field(min_length=10)
    data_inicial: date


class ServicoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cliente_id: int
    prestador_id: int
    nome: str
    endereco: str
    descricao: str
    data_inicial: date
    data_final: Optional[date]
    status: str

class ServicoDecisao(BaseModel):
    """O que o prestador envia: aceitar ou recusar. Qualquer outro valor é rejeitado (422)."""
    decisao: Literal["ACEITAR", "RECUSAR"]