# app/main.py
# Ponto de entrada da API.

from fastapi import FastAPI

import app.models  # noqa: F401  (carrega todos os models)
from app.routers.cliente_roteador import roteador_clientes

app = FastAPI(title="Plataforma de Serviços Autônomos", version="0.1.0")

app.include_router(roteador_clientes)