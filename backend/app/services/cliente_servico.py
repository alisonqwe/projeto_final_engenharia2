# app/services/cliente_servico.py
# Serviço: regras de negócio do cliente. Não sabe nada de HTTP.

from sqlalchemy.orm import Session

from app.excecoes import ConflitoDeDadosErro
from app.models.cliente import Cliente
from app.repositories import cliente_repositorio
from app.schemas.cliente import ClienteCadastro
from app.seguranca import gerar_hash_senha


def cadastrar_cliente(sessao_banco: Session, dados_cadastro: ClienteCadastro) -> Cliente:
    """RF01: cadastra um cliente, recusando dados que já existem."""
    if cliente_repositorio.buscar_cliente_por_email(sessao_banco, dados_cadastro.email):
        raise ConflitoDeDadosErro("E-mail já cadastrado.")
    if cliente_repositorio.buscar_cliente_por_cpf(sessao_banco, dados_cadastro.cpf):
        raise ConflitoDeDadosErro("CPF já cadastrado.")
    if cliente_repositorio.buscar_cliente_por_contato(sessao_banco, dados_cadastro.contato):
        raise ConflitoDeDadosErro("Contato já cadastrado.")

    novo_cliente = Cliente(
        nome=dados_cadastro.nome,
        email=dados_cadastro.email,
        senha_hash=gerar_hash_senha(dados_cadastro.senha),  # nunca guarda a senha pura
        contato=dados_cadastro.contato,
        endereco=dados_cadastro.endereco,
        cpf=dados_cadastro.cpf,
    )
    return cliente_repositorio.criar_cliente(sessao_banco, novo_cliente)