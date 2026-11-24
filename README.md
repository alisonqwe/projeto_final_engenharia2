# Plataforma de Intermediação e Conexão de Serviços Autônomos

Plataforma que conecta **clientes** a **trabalhadores autônomos** (pedreiros, eletricistas, encanadores, montadores). O cliente busca prestadores e solicita serviços; o prestador aceita ou recusa os pedidos.

Projeto da disciplina **Engenharia de Software II** (prof. Raí Araújo de Miranda), Bacharelado em Sistemas de Informação, UFPI, Campus Senador Helvídio Nunes de Barros (Picos-PI).

## Situação do projeto

| Parte | Situação |
|---|---|
| Back-end (API REST + banco de dados) | Funcionalidades principais implementadas; 22 casos manuais documentados e 8 testes automatizados |
| Front-end (React) | Em desenvolvimento |

## Equipe

- Alison Santos
- Breno
- Kleber Moura
- Lyan Fernando

## Funcionalidades implementadas (back-end)

| Requisito | Funcionalidade | Rota |
|---|---|---|
| RF01 | Cadastro de cliente | `POST /clientes` |
| RF01 | Cadastro de prestador | `POST /prestadores` |
| RF02 | Login (devolve um token JWT) | `POST /login` |
| RF04 | Busca de prestadores por especialidade e bairro, com paginação | `GET /prestadores` |
| RF06 | Solicitação de serviço (somente cliente logado) | `POST /servicos` |
| RF07 | Aceitar ou recusar um serviço (somente o prestador dono dele) | `PATCH /servicos/{id}/resposta` |
| A definir | Consultar os serviços do cliente ou prestador autenticado | `GET /servicos` |

## Tecnologias

- **Back-end:** Python 3, FastAPI e Uvicorn, SQLAlchemy e PyMySQL, Pydantic, bcrypt, PyJWT e python-dotenv
- **Banco de dados:** MariaDB / MySQL
- **Front-end:** React com Vite (em desenvolvimento)

## Estrutura do repositório

```
.
├── backend/                 # API em FastAPI
├── frontend/                # interface em React (em desenvolvimento)
├── diagramas do projeto/    # diagrama de classes, diagrama do banco e script SQL
├── README.md
└── LICENSE
```

### Arquitetura do back-end

Arquitetura em **camadas**, com uma pasta para cada responsabilidade:

```
backend/
├── app/
│   ├── main.py            # inicia a API e registra as rotas
│   ├── database.py        # conexão com o banco
│   ├── dependencias.py    # quem está logado e se pode fazer a ação
│   ├── seguranca.py       # hash de senha e tokens JWT
│   ├── excecoes.py        # erros de regra de negócio
│   ├── models/            # classes que representam as tabelas
│   ├── schemas/           # validação do que entra e sai da API
│   ├── repositories/      # acesso ao banco (consultas e gravações)
│   ├── services/          # regras de negócio
│   └── routers/           # rotas HTTP
├── tests/
├── .env.example           # modelo do arquivo de configuração
└── requirements.txt
```

Fluxo de uma requisição: **rota → schema (validação) → serviço (regras) → repositório → banco**.

## Banco de dados

Seis tabelas: `clientes`, `prestadores`, `servicos`, `avaliacoes`, `portfolios` e `fotos`.
O script de criação está em `diagramas do projeto/plataforma_servicos_schema.sql`, e o diagrama em `diagramas do projeto/plataforma_servicos.png`.

## Como executar

### 1. Pré-requisitos

- Python 3.10 ou superior
- MariaDB ou MySQL em execução
- Git

### 2. Baixar o projeto

```bash
git clone <link-do-repositorio>
cd <pasta-do-repositorio>
```

### 3. Criar o banco

No terminal, na raiz do repositório:

```bash
# Cria o banco
mariadb -u root -p -e "CREATE DATABASE plataforma_servicos CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Cria as tabelas
mariadb -u root -p plataforma_servicos < "diagramas do projeto/plataforma_servicos_schema.sql"
```

(Se usar MySQL, troque `mariadb` por `mysql`.)

Crie um usuário só para a aplicação, com acesso apenas a esse banco:

```sql
CREATE USER 'plataforma_app'@'localhost' IDENTIFIED BY 'escolha_uma_senha';
GRANT ALL PRIVILEGES ON plataforma_servicos.* TO 'plataforma_app'@'localhost';
FLUSH PRIVILEGES;
```

### 4. Configurar o back-end

```bash
cd backend
python -m venv venv
source venv/bin/activate         no Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Crie o arquivo `.env` a partir do modelo e preencha com os seus dados:

```bash
cp .env.example .env             no Windows: copy .env.example .env
```

O `.env` guarda a senha do banco e o segredo dos tokens. **Ele nunca vai para o Git** (já está no `.gitignore`). Para gerar o segredo dos tokens:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Subir a API

Dentro de `backend`, com o ambiente virtual ativo:

```bash
python -m uvicorn app.main:app --reload
```

A documentação interativa, onde dá para testar todas as rotas, fica em **http://127.0.0.1:8000/docs**.

Para as rotas protegidas: faça `POST /login`, copie o `token_acesso`, clique em **Authorize** e cole só o token.

## Exemplo de uso (pela documentação interativa)

1. Cadastre um cliente (`POST /clientes`) e um prestador (`POST /prestadores`). Use dados fictícios (CPF, telefone, e-mail).
2. Faça `POST /login` como cliente, copie o `token_acesso`, clique em **Authorize** e cole só o token.
3. Busque prestadores com `GET /prestadores?especialidade=eletric` e anote o `id` do prestador escolhido.
4. Solicite o serviço com `POST /servicos`, informando o `prestador_id`. Anote o `id` do serviço na resposta.
5. Faça `POST /login` como prestador (`tipo_usuario: "PRESTADOR"`) e troque o token no **Authorize**.
6. Responda com `PATCH /servicos/{id}/resposta`, enviando `{"decisao": "ACEITAR"}` ou `{"decisao": "RECUSAR"}`.

## Como colaborar

1. **Atualize** o seu repositório antes de começar: `git pull`.
2. **Crie uma branch** para o que vai fazer, com um nome claro:
   `git checkout -b feature/nome-da-tarefa`
3. **Faça commits pequenos**, com mensagens que dizem o que mudou, por exemplo:
   `feat: adiciona rota para listar serviços`, `fix: corrige validação do CPF`, `docs: atualiza o README`, `test: adiciona testes do login`.
4. **Teste antes de enviar**: execute `python -m pytest -v` na pasta `backend` e confira em `/docs` as rotas alteradas.
5. **Envie a branch**: `git push -u origin feature/nome-da-tarefa`, e abra um *Pull Request* no GitHub para o grupo revisar.

Regras importantes:

- **Nunca** envie o `.env`, a pasta `venv/` nem `node_modules/` (o `.gitignore` já os protege, mas confira com `git status` antes de cada commit).
- Use sempre **dados fictícios** em testes e prints (CPF, telefone, e-mail).
- A pasta `backend/` segue a arquitetura em camadas: regra de negócio fica em `services/`, acesso ao banco em `repositories/`, e as rotas só recebem e respondem.

## Tarefas em aberto

- [ ] Front-end em React: entrar e cadastrar, buscar prestadores, solicitar serviço, meus serviços
- [ ] Concluir e cancelar serviço
- [ ] Avaliação do prestador após o serviço concluído
- [ ] Gerenciamento e visualização do perfil, portfólio e fotos
- [ ] Painel administrativo

## Testes

### Testes automatizados

Os testes automatizados da API ficam em `backend/tests/` e usam um banco SQLite temporário em memória. Não é necessário iniciar o MySQL para executá-los.

Na pasta `backend`, instale as dependências e execute:

```bash
pip install -r requirements.txt
python -m pytest -v
```

Atualmente, há oito testes automatizados cobrindo cadastro de cliente, conflito por cadastro duplicado, login válido e inválido, busca filtrada de prestadores, solicitação de serviço, listagem de serviços restrita ao cliente ou prestador autenticado e resposta do prestador.

### Testes manuais

Os casos de teste manuais CT01 a CT22, com resultados esperados e obtidos, estão descritos no relatório da entrega. Foram executados pela documentação interativa (`/docs`).

## Limitações atuais

- Front-end ainda em desenvolvimento.
- Sem painel administrativo, rotas de portfólio e fotos e integração com WhatsApp.
- Não há rotas para concluir ou cancelar um serviço, nem para listar os serviços de cada usuário.
- A cobertura automatizada atual contempla os oito casos descritos acima; os demais cenários ainda dependem de testes manuais.