# app/dependencias.py
# Dependências reutilizáveis: descobrem QUEM está logado e se PODE fazer a ação.

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.seguranca import ler_token_acesso

# Faz o /docs mostrar o botão "Authorize" (cadeado) para colar o token
esquema_bearer = HTTPBearer()


def obter_usuario_logado(
    credenciais: HTTPAuthorizationCredentials = Depends(esquema_bearer),
) -> dict:
    """Lê o token do cabeçalho e devolve {"id": ..., "tipo": ...}."""
    try:
        conteudo_token = ler_token_acesso(credenciais.credentials)
    except jwt.PyJWTError:
        # Assinatura falsa, token alterado ou expirado
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido ou expirado.")
    return {"id": int(conteudo_token["sub"]), "tipo": conteudo_token["tipo"]}


def exigir_cliente(usuario_logado: dict = Depends(obter_usuario_logado)) -> dict:
    """Só deixa passar quem está logado como CLIENTE."""
    if usuario_logado["tipo"] != "CLIENTE":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Apenas clientes podem realizar esta ação.")
    return usuario_logado


def exigir_prestador(usuario_logado: dict = Depends(obter_usuario_logado)) -> dict:
    """Só deixa passar quem está logado como PRESTADOR."""
    if usuario_logado["tipo"] != "PRESTADOR":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Apenas prestadores podem realizar esta ação.")
    return usuario_logado
