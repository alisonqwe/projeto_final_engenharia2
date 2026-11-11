# app/seguranca.py
# Funções de segurança: a senha NUNCA é guardada em texto puro, só o hash.

import bcrypt


def gerar_hash_senha(senha_em_texto: str) -> str:
    """Transforma a senha em um hash irreversível (bcrypt, com sal aleatório)."""
    hash_em_bytes = bcrypt.hashpw(senha_em_texto.encode("utf-8"), bcrypt.gensalt())
    return hash_em_bytes.decode("utf-8")


def verificar_senha(senha_em_texto: str, senha_hash: str) -> bool:
    """Confere se a senha digitada corresponde ao hash guardado (usado no login)."""
    return bcrypt.checkpw(senha_em_texto.encode("utf-8"), senha_hash.encode("utf-8"))