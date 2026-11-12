# app/schemas/prestador.py
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PrestadorCadastro(BaseModel):
    """O que o prestador envia para se cadastrar."""
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=72)
    contato: str = Field(min_length=10, max_length=20)
    endereco: Optional[str] = Field(default=None, max_length=200)
    bairro: Optional[str] = Field(default=None, max_length=80)
    cpf: str = Field(pattern=r"^\d{11}$")
    especialidade: str = Field(min_length=3, max_length=80)   # ex.: "Eletricista"
    disponibilidade: Optional[str] = Field(default=None, max_length=100)
    descricao_profissional: Optional[str] = None


class PrestadorResposta(BaseModel):
    """O que a API devolve: sem senha e sem CPF."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    email: EmailStr
    contato: str
    endereco: Optional[str]
    bairro: Optional[str]
    especialidade: str
    disponibilidade: Optional[str]
    descricao_profissional: Optional[str]
    data_cadastro: Optional[datetime]



class PrestadorBusca(BaseModel):
    """Resposta pública da busca: só o necessário para escolher um prestador."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    especialidade: str
    bairro: Optional[str]
    disponibilidade: Optional[str]
    descricao_profissional: Optional[str]