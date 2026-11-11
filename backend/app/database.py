# backend/app/database.py
# Responsável por UMA coisa: conectar a API ao banco de dados MySQL.

import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Lê o arquivo .env e coloca os valores nas variáveis de ambiente
load_dotenv()

# Busca cada dado de conexão que está no .env
usuario_banco = os.getenv("DB_USUARIO")
senha_banco = quote_plus(os.getenv("DB_SENHA", ""))  # protege símbolos especiais na senha
host_banco = os.getenv("DB_HOST")
porta_banco = os.getenv("DB_PORTA")
nome_banco = os.getenv("DB_NOME")

# Endereço completo do banco no formato que o SQLAlchemy entende:
# mysql+pymysql://usuario:senha@host:porta/nome_do_banco
url_conexao_banco = (
    f"mysql+pymysql://{usuario_banco}:{senha_banco}"
    f"@{host_banco}:{porta_banco}/{nome_banco}"
)

# Motor de conexão: pool_pre_ping testa se a conexão ainda está viva antes de usar
motor_conexao = create_engine(url_conexao_banco, pool_pre_ping=True)

# Fábrica de sessões: cada chamada cria uma nova "conversa" com o banco
fabrica_sessoes = sessionmaker(bind=motor_conexao, autoflush=False, autocommit=False)

# Classe mãe de todos os models (as classes que representam tabelas)
ClasseBaseModelos = declarative_base()


def obter_sessao_banco():
    """Abre uma sessão para a requisição e garante que ela seja fechada no fim."""
    sessao_banco = fabrica_sessoes()
    try:
        yield sessao_banco  # entrega a sessão para quem pediu (as rotas)
    finally:
        sessao_banco.close()  # fecha sempre, mesmo que ocorra erro