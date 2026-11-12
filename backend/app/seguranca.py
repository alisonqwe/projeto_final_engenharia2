# app/seguranca.py
# Funções de segurança: a senha NUNCA é guardada em texto puro, só o hash.

import bcrypt
import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv

load_dotenv()

SEGREDO_JWT = os.getenv("JWT_SEGREDO")  # vem do .env, nunca fica no código
ALGORITMO_JWT = "HS256"
MINUTOS_VALIDADE_TOKEN = 60


def gerar_hash_senha(senha_em_texto: str) -> str:
    """Transforma a senha em um hash irreversível (bcrypt, com sal aleatório)."""
    hash_em_bytes = bcrypt.hashpw(senha_em_texto.encode("utf-8"), bcrypt.gensalt())
    return hash_em_bytes.decode("utf-8")


def verificar_senha(senha_em_texto: str, senha_hash: str) -> bool:
    """Confere se a senha digitada corresponde ao hash guardado (usado no login)."""
    return bcrypt.checkpw(senha_em_texto.encode("utf-8"), senha_hash.encode("utf-8"))



def criar_token_acesso(id_usuario: int, tipo_usuario: str) -> str:
    """Cria o token que prova quem é o usuário logado (expira em 60 minutos)."""
    momento_expiracao = datetime.now(timezone.utc) + timedelta(minutes=MINUTOS_VALIDADE_TOKEN)
    conteudo_token = {
        "sub": str(id_usuario),   # "sub" = a quem o token pertence
        "tipo": tipo_usuario,     # CLIENTE ou PRESTADOR
        "exp": momento_expiracao,
    }
    return jwt.encode(conteudo_token, SEGREDO_JWT, algorithm=ALGORITMO_JWT)


def ler_token_acesso(token: str) -> dict:
    """Confere a assinatura e a validade do token. Lança erro se for inválido."""
    return jwt.decode(token, SEGREDO_JWT, algorithms=[ALGORITMO_JWT])