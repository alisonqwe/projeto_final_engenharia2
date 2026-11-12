# app/services/prestador_servico.py
from sqlalchemy.orm import Session

from app.excecoes import ConflitoDeDadosErro
from app.models.prestador import Prestador
from app.repositories import prestador_repositorio
from app.schemas.prestador import PrestadorCadastro
from app.seguranca import gerar_hash_senha


def cadastrar_prestador(sessao_banco: Session, dados_cadastro: PrestadorCadastro) -> Prestador:
    """RF01: cadastra um prestador, recusando dados que já existem."""
    if prestador_repositorio.buscar_prestador_por_email(sessao_banco, dados_cadastro.email):
        raise ConflitoDeDadosErro("E-mail já cadastrado.")
    if prestador_repositorio.buscar_prestador_por_cpf(sessao_banco, dados_cadastro.cpf):
        raise ConflitoDeDadosErro("CPF já cadastrado.")
    if prestador_repositorio.buscar_prestador_por_contato(sessao_banco, dados_cadastro.contato):
        raise ConflitoDeDadosErro("Contato já cadastrado.")

    novo_prestador = Prestador(
        nome=dados_cadastro.nome,
        email=dados_cadastro.email,
        senha_hash=gerar_hash_senha(dados_cadastro.senha),
        contato=dados_cadastro.contato,
        endereco=dados_cadastro.endereco,
        bairro=dados_cadastro.bairro,
        cpf=dados_cadastro.cpf,
        especialidade=dados_cadastro.especialidade,
        disponibilidade=dados_cadastro.disponibilidade,
        descricao_profissional=dados_cadastro.descricao_profissional,
    )
    return prestador_repositorio.criar_prestador(sessao_banco, novo_prestador)


def buscar_prestadores(sessao_banco: Session, especialidade, bairro, pagina: int, limite: int):
    """RF04: busca prestadores por especialidade e bairro, com paginação."""
    # Página 1 começa na posição 0, página 2 em "limite", e assim por diante
    deslocamento = (pagina - 1) * limite
    return prestador_repositorio.buscar_prestadores_com_filtros(
        sessao_banco, especialidade, bairro, limite, deslocamento
    )