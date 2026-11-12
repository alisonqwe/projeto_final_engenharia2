# app/services/autenticacao_servico.py
from sqlalchemy.orm import Session

from app.excecoes import CredenciaisInvalidasErro
from app.repositories import cliente_repositorio, prestador_repositorio
from app.schemas.autenticacao import LoginRequisicao, TokenResposta
from app.seguranca import criar_token_acesso, verificar_senha


def fazer_login(sessao_banco: Session, dados_login: LoginRequisicao) -> TokenResposta:
    """RF02: confere e-mail e senha e devolve um token de acesso."""
    # Procura na tabela certa, conforme o tipo de usuário
    if dados_login.tipo_usuario == "CLIENTE":
        usuario_encontrado = cliente_repositorio.buscar_cliente_por_email(sessao_banco, dados_login.email)
    else:
        usuario_encontrado = prestador_repositorio.buscar_prestador_por_email(sessao_banco, dados_login.email)

    # Mensagem igual para "e-mail não existe" e "senha errada": não revela qual dos dois falhou
    if usuario_encontrado is None or not verificar_senha(dados_login.senha, usuario_encontrado.senha_hash):
        raise CredenciaisInvalidasErro("E-mail ou senha incorretos.")

    token = criar_token_acesso(usuario_encontrado.id, dados_login.tipo_usuario)
    return TokenResposta(token_acesso=token)