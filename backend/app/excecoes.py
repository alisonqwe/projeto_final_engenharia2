# app/excecoes.py
# Erros de regra de negócio. A camada de serviço os lança e a rota os traduz para HTTP.

class ConflitoDeDadosErro(Exception):
    """Dado que deveria ser único (e-mail, CPF, contato) já existe."""