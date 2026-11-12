# app/excecoes.py
# Erros de regra de negócio. A camada de serviço os lança e a rota os traduz para HTTP.

class ConflitoDeDadosErro(Exception):
    """Dado que deveria ser único (e-mail, CPF, contato) já existe."""


class CredenciaisInvalidasErro(Exception):
    """E-mail ou senha incorretos no login."""

class RecursoNaoEncontradoErro(Exception):
    """O registro procurado (prestador, serviço...) não existe."""


class RegraDeNegocioErro(Exception):
    """A ação viola uma regra do negócio (ex.: data no passado)."""

class AcessoNegadoErro(Exception):
    """O usuário está logado, mas não tem permissão sobre este recurso."""

