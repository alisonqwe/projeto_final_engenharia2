import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool


BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

os.environ["JWT_SEGREDO"] = "chave-secreta-apenas-para-testes"
os.environ["DB_USUARIO"] = "teste"
os.environ["DB_SENHA"] = "teste"
os.environ["DB_HOST"] = "localhost"
os.environ["DB_PORTA"] = "3306"
os.environ["DB_NOME"] = "teste"

from app.database import ClasseBaseModelos, obter_sessao_banco
from app.main import app
from app.models import Cliente, Prestador, Servico


@pytest.fixture
def engine():
    motor = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    ClasseBaseModelos.metadata.create_all(bind=motor)
    yield motor
    ClasseBaseModelos.metadata.drop_all(bind=motor)
    motor.dispose()


@pytest.fixture
def sessao_banco(engine):
    fabrica = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    sessao = fabrica()
    try:
        yield sessao
    finally:
        sessao.close()


@pytest.fixture
def cliente_teste(sessao_banco):
    def substituir_sessao():
        yield sessao_banco

    app.dependency_overrides[obter_sessao_banco] = substituir_sessao
    with TestClient(app) as cliente:
        yield cliente
    app.dependency_overrides.clear()

