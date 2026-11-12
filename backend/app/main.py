# app/main.py
# Ponto de entrada da API.

from fastapi import FastAPI

import app.models  # noqa: F401
from app.routers.autenticacao_roteador import roteador_autenticacao
from app.routers.cliente_roteador import roteador_clientes
from app.routers.prestador_roteador import roteador_prestadores
from app.routers.servico_roteador import roteador_servicos

app = FastAPI(title="Plataforma de Serviços Autônomos", version="0.1.0")

app.include_router(roteador_clientes)
app.include_router(roteador_prestadores)
app.include_router(roteador_servicos)
app.include_router(roteador_autenticacao)