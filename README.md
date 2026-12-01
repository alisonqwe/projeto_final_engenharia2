# Conecta Serviços — Plataforma de Intermediação e Conexão de Serviços Autônomos

Plataforma que conecta **clientes** a **trabalhadores autônomos** (pedreiros, eletricistas, encanadores, montadores). O cliente busca prestadores por especialidade e bairro e solicita serviços; o prestador acompanha e aceita ou recusa os pedidos.

Projeto da disciplina **Engenharia de Software II** (prof. Raí Araújo de Miranda), Bacharelado em Sistemas de Informação, UFPI — Campus Senador Helvídio Nunes de Barros (Picos-PI).

## Situação do projeto

| Parte | Situação |
|---|---|
| Back-end (API REST + banco de dados) | Funcionalidades principais implementadas; 22 casos manuais documentados e 8 testes automatizados |
| Front-end (React + Vite) | Implementado com identidade visual padronizada (regra 60-30-10) e integrado às rotas principais da API |

## Equipe

- Alison Santos
- Breno Rodrigues
- Kleber Moura
- Lyan Fernando

## Funcionalidades implementadas

| Requisito | Funcionalidade | Rota na API |
|---|---|---|
| RF01 | Cadastro de cliente | `POST /clientes` |
| RF01 | Cadastro de prestador | `POST /prestadores` |
| RF02 | Login (devolve um token JWT) | `POST /login` |
| RF04 | Busca de prestadores por especialidade e bairro, com paginação | `GET /prestadores` |
| RF06 | Solicitação de serviço (somente cliente logado) | `POST /servicos` |
| RF07 | Aceitar ou recusar um serviço (somente o prestador dono dele) | `PATCH /servicos/{id}/resposta` |
| — | Consultar os serviços do cliente ou prestador autenticado | `GET /servicos` |

## Tecnologias e Identidade Visual

- **Back-end:** Python 3.10+, FastAPI, Uvicorn, SQLAlchemy, PyMySQL, Pydantic, bcrypt, PyJWT e python-dotenv
- **Banco de dados:** MariaDB / MySQL
- **Front-end:** React 19, Vite 8, Lucide Icons e CSS puro com variáveis customizadas
- **Paleta de Cores (Regra 60-30-10):**
  - **60% Neutros (Base):** `#f7f8fa` (fundo) e `#ffffff` (superfícies e cartões)
  - **30% Secundárias (Identidade e apoio):** `#5E779F` (azul ardósia) e `#A384B0` (lilás suave)
  - **10% Destaque (Ações e CTAs):** `#EF9500` (âmbar vibrante)

## Estrutura do repositório

```text
.
├── backend/                 # API REST em FastAPI
│   └── README.md            # Documentação detalhada do back-end, banco e testes
├── frontend/                # Interface web em React + Vite
│   └── README.md            # Documentação detalhada do front-end e identidade visual
├── diagramas do projeto/    # Diagrama de classes, diagrama do banco e script SQL
├── prints_testes/           # Evidências de execução e testes
├── README.md                # Visão geral e guia rápido (este arquivo)
└── LICENSE
```

## Guia rápido de execução (Linux e Windows)

### 1. Pré-requisitos

- Python 3.10 ou superior
- Node.js 20.19+ ou 22+ (com `npm`)
- MariaDB ou MySQL em execução
- Git

### 2. Clonar o repositório

```bash
git clone [https://github.com/alisonqwe/projeto_final_engenharia2.git](https://github.com/alisonqwe/projeto_final_engenharia2.git)
cd projeto_final_engenharia2
```

### 3. Criar o banco de dados

Na raiz do repositório, execute no terminal (troque `mariadb` por `mysql` se usar MySQL):

```bash
mariadb -u root -p -e "CREATE DATABASE plataforma_servicos CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mariadb -u root -p plataforma_servicos < "diagramas do projeto/plataforma_servicos_schema.sql"
```

### 4. Subir o Back-end (Terminal 1)

#### Linux / macOS
```bash
cd backend
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python -m uvicorn app.main:app --reload
```

#### Windows (PowerShell / CMD)
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
python -m uvicorn app.main:app --reload
```

> Lembre-se de preencher o `backend/.env` com a senha do banco e a chave JWT antes de iniciar (detalhes em [`backend/README.md`](./backend/README.md)). A API ficará disponível em `http://127.0.0.1:8000` e a documentação interativa em `http://127.0.0.1:8000/docs`.

### 5. Subir o Front-end (Terminal 2)

#### Linux / macOS
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

#### Windows (PowerShell / CMD)
```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

> A interface web abrirá em `http://localhost:5173`.

## Documentação específica

- **Back-end (arquitetura, banco, Swagger e Pytest):** [`backend/README.md`](./backend/README.md)
- **Front-end (telas, paleta 60-30-10, configuração e fluxo de teste):** [`frontend/README.md`](./frontend/README.md)

## Como colaborar

1. **Atualize** o repositório antes de começar: `git pull`.
2. **Crie uma branch** para a tarefa:
   ```bash
   git checkout -b feature/nome-da-tarefa
   ```
3. **Faça commits pequenos e descritivos**, por exemplo:
   `feat: adiciona rota para listar serviços`, `fix: corrige validação do CPF`, `docs: atualiza o README`, `test: adiciona testes do login`.
4. **Teste antes de enviar:** execute `python -m pytest -v` em `backend/` e valide o fluxo no front-end ou em `/docs`.
5. **Envie a branch** e abra um *Pull Request* no GitHub:
   ```bash
   git push -u origin feature/nome-da-tarefa
   ```

Regras importantes:

- **Nunca** envie `.env`, `venv/`, `.venv/` ou `node_modules/` (já estão no `.gitignore`, mas confira sempre com `git status`).
- Use sempre **dados fictícios** em testes e prints (CPF, telefone, e-mail).
- A pasta `backend/` segue arquitetura em camadas: regra de negócio fica em `services/`, acesso ao banco em `repositories/` e as rotas apenas recebem e respondem.

## Tarefas futuras e limitações atuais

- [ ] Concluir e cancelar serviço (`PATCH` / rotas de finalização)
- [ ] Avaliação do prestador após o serviço concluído
- [ ] Gerenciamento e visualização de perfil, portfólio e fotos
- [ ] Painel administrativo e integração com WhatsApp