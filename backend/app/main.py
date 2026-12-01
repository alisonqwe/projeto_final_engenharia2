# app/main.py
# Ponto de entrada da API.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import app.models  # noqa: F401
from app.routers.autenticacao_roteador import roteador_autenticacao
from app.routers.cliente_roteador import roteador_clientes
from app.routers.prestador_roteador import roteador_prestadores
from app.routers.servico_roteador import roteador_servicos

app = FastAPI(title="Plataforma de Serviços Autônomos", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(roteador_clientes)
app.include_router(roteador_prestadores)
app.include_router(roteador_servicos)
app.include_router(roteador_autenticacao)