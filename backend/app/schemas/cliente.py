# app/schemas/cliente.py
# Schemas = formato dos dados que ENTRAM e SAEM da API, com validação automática.

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClienteCadastro(BaseModel):
    """O que o cliente envia para se cadastrar."""
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=72)       # mínimo de 8 caracteres
    contato: str = Field(min_length=10, max_length=20)
    endereco: Optional[str] = Field(default=None, max_length=200)
    cpf: str = Field(pattern=r"^\d{11}$")                  # exatamente 11 números


class ClienteResposta(BaseModel):
    """O que a API devolve: sem senha e sem CPF (dados sensíveis, LGPD)."""
    model_config = ConfigDict(from_attributes=True)  # permite ler direto do model

    id: int
    nome: str
    email: EmailStr
    contato: str
    endereco: Optional[str]
    data_cadastro: Optional[datetime]