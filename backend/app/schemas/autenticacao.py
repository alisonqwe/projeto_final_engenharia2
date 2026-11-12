# app/schemas/autenticacao.py
from typing import Literal

from pydantic import BaseModel, EmailStr


class LoginRequisicao(BaseModel):
    email: EmailStr
    senha: str
    tipo_usuario: Literal["CLIENTE", "PRESTADOR"]   # só aceita um desses dois valores


class TokenResposta(BaseModel):
    token_acesso: str
    tipo_token: str = "bearer"