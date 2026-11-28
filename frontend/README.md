# Front-end — Conecta Serviços

Interface React + Vite integrada às rotas existentes da API FastAPI.

## Funcionalidades disponíveis

- Cadastro de cliente e de prestador, com os campos exigidos pela API.
- Login por tipo de usuário (cliente ou prestador), com token JWT armazenado no navegador.
- Busca de prestadores por especialidade e bairro.
- Solicitação de serviço por cliente autenticado.
- Listagem dos serviços do usuário autenticado.
- Aceitar ou recusar solicitações pendentes como prestador.
- Mensagens de erro retornadas pela API e validações básicas nos formulários.

## Como executar

### 1. Inicie o banco e o back-end

Siga as instruções do README da raiz do projeto para configurar o MariaDB/MySQL e o arquivo `backend/.env`.

No terminal:

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

A API ficará em `http://127.0.0.1:8000`. Confira `http://127.0.0.1:8000/docs`.

### 2. Inicie o front-end

Abra outro terminal:

```bash
cd frontend
npm install
npm run dev
```

Acesse o endereço mostrado pelo Vite, normalmente `http://localhost:5173`.

Por padrão, o front-end usa `http://127.0.0.1:8000`. Se a API estiver em outro endereço, copie `.env.example` para `.env` e altere `VITE_API_URL`. Reinicie o Vite depois de alterar o `.env`.

## Fluxo rápido de teste

1. Cadastre uma conta de prestador e outra de cliente (use dados fictícios; o CPF deve ter 11 dígitos).
2. Entre como cliente.
3. Na busca, localize o prestador pela especialidade ou bairro e envie uma solicitação com data futura.
4. Saia e entre como prestador.
5. Abra **Meus serviços** e aceite ou recuse a solicitação.
6. Entre novamente como cliente para acompanhar a atualização do status.

## Observações e limites da API atual

- O token JWT expira em 60 minutos. Se uma chamada protegida retornar 401, entre novamente.
- A API não possui rota para concluir ou cancelar serviços; essas ações não foram simuladas no front-end.
- A resposta da API de serviços não inclui nome/contato do prestador, por isso a tela exibe o identificador do prestador.
- A busca carrega até 50 resultados por consulta. A API permite paginação, mas esta interface não implementa controles de páginas.
- O CORS foi habilitado no `backend/app/main.py` para `localhost:5173` e `127.0.0.1:5173`. Para produção, configure a origem real do site.
