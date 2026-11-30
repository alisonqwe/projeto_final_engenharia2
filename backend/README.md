# Back-end — Conecta Serviços (API REST)

API desenvolvida em **FastAPI** com banco **MariaDB / MySQL**, responsável pelo cadastro e autenticação de clientes e prestadores, busca filtrada de profissionais e gerenciamento de solicitações de serviço.

## Arquitetura do back-end

Arquitetura em **camadas**, com responsabilidade isolada por diretório:

```text
backend/
├── app/
│   ├── main.py            # Inicia a API, configura CORS e registra as rotas
│   ├── database.py        # Conexão e sessão com o banco de dados
│   ├── dependencias.py    # Autenticação JWT e controle de perfil (CLIENTE/PRESTADOR)
│   ├── seguranca.py       # Hash de senha (bcrypt) e geração/validação de tokens JWT
│   ├── excecoes.py        # Exceções de regra de negócio
│   ├── models/            # Modelos ORM (SQLAlchemy)
│   ├── schemas/           # Validação e serialização de entrada/saída (Pydantic)
│   ├── repositories/      # Acesso ao banco (consultas e gravações)
│   ├── services/          # Regras de negócio
│   └── routers/           # Endpoints HTTP
├── tests/                 # Testes automatizados (Pytest)
├── .env.example           # Modelo de variáveis de ambiente
├── pytest.ini             # Configuração do Pytest
└── requirements.txt       # Dependências Python
```

Fluxo de uma requisição: **rota → schema (validação) → serviço (regras) → repositório → banco**.

## Banco de dados

Seis tabelas: `clientes`, `prestadores`, `servicos`, `avaliacoes`, `portfolios` e `fotos`.
O script DDL está em `diagramas do projeto/plataforma_servicos_schema.sql` e o diagrama em `diagramas do projeto/plataforma_servicos.png`.

### Criação do banco e usuário (na raiz do repositório)

Troque `mariadb` por `mysql` caso utilize MySQL:

```bash
# Cria o banco
mariadb -u root -p -e "CREATE DATABASE plataforma_servicos CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Cria as tabelas
mariadb -u root -p plataforma_servicos < "diagramas do projeto/plataforma_servicos_schema.sql"
```

Crie um usuário dedicado para a aplicação com acesso restrito a esse banco:

```sql
CREATE USER 'plataforma_app'@'localhost' IDENTIFIED BY 'escolha_uma_senha';
GRANT ALL PRIVILEGES ON plataforma_servicos.* TO 'plataforma_app'@'localhost';
FLUSH PRIVILEGES;
```

## Configuração e instalação

### Linux / macOS

```bash
cd backend
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

### Windows (PowerShell / CMD)

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
```

> **Nota (Windows):** Caso o PowerShell bloqueie a ativação do ambiente virtual, execute antes:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Configurando o `.env`

Abra o arquivo `backend/.env` e preencha os dados de acesso ao banco e o segredo do JWT. Para gerar uma chave segura para os tokens:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Executando a API

Com o ambiente virtual (`venv`) ativado dentro de `backend/`:

```bash
python -m uvicorn app.main:app --reload
```

- **URL Base:** `http://127.0.0.1:8000`
- **Swagger UI (Documentação interativa):** `http://127.0.0.1:8000/docs`

### Exemplo de uso pela documentação interativa (`/docs`)

1. Cadastre um cliente (`POST /clientes`) e um prestador (`POST /prestadores`) usando dados fictícios (CPF com 11 dígitos, telefone, e-mail).
2. Faça `POST /login` como cliente, copie o `token_acesso`, clique em **Authorize** e cole apenas o token.
3. Busque prestadores com `GET /prestadores?especialidade=eletric` e anote o `id` do prestador.
4. Solicite o serviço com `POST /servicos`, informando o `prestador_id`, e anote o `id` do serviço retornado.
5. Faça `POST /login` como prestador (`tipo_usuario: "PRESTADOR"`) e atualize o token no **Authorize**.
6. Responda o pedido em `PATCH /servicos/{id}/resposta` enviando `{"decisao": "ACEITAR"}` ou `{"decisao": "RECUSAR"}`.

## Testes

### Testes automatizados (Pytest)

Os testes ficam em `backend/tests/` e utilizam um banco SQLite temporário em memória (não exigem o MariaDB/MySQL em execução).

Com o `venv` ativado na pasta `backend/`:

```bash
python -m pytest -v
```

Há **8 testes automatizados** cobrindo cadastro de cliente, conflito por cadastro duplicado, login válido e inválido, busca filtrada de prestadores, solicitação de serviço, listagem restrita ao usuário autenticado e resposta do prestador.

### Testes manuais

Os casos de teste manuais **CT01 a CT22**, com resultados esperados e obtidos, estão documentados no relatório da entrega e foram validados via `/docs`.