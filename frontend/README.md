# Front-end — Conecta Serviços

Interface web desenvolvida em **React + Vite**, integrada às rotas da API FastAPI para cadastro, autenticação, busca de profissionais e gerenciamento de solicitações de serviço.

## Estrutura de pastas

```text
frontend/
├── src/
│   ├── api.js           # Cliente HTTP para comunicação com a API REST
│   ├── App.jsx          # Componente principal, navegação e telas da aplicação
│   ├── main.jsx         # Ponto de entrada da aplicação React
│   └── style.css        # Estilização global da interface
├── index.html           # Template HTML principal
├── .env.example         # Modelo de variáveis de ambiente
└── package.json         # Dependências e scripts NPM
```

## Funcionalidades disponíveis

- Cadastro de **Cliente** e de **Prestador**, com validações básicas e campos específicos por perfil.
- Login por tipo de conta (`CLIENTE` ou `PRESTADOR`), com armazenamento do token JWT no navegador.
- Busca de prestadores filtrada por **especialidade** e **bairro**.
- Modal de solicitação de serviço por cliente autenticado.
- Listagem e acompanhamento de **Meus serviços** para o usuário autenticado.
- Aceitar ou recusar solicitações com status `PENDENTE` na visão do prestador.
- Exibição amigável das mensagens de erro retornadas pela API.

## Como executar

### 1. Inicie o banco e o back-end

Certifique-se de que o banco de dados e a API FastAPI estejam rodando em `http://127.0.0.1:8000` (consulte [`../backend/README.md`](../backend/README.md)).

### 2. Instale e inicie o front-end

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

Acesse o endereço exibido no terminal (normalmente `http://localhost:5173`).

> Por padrão, o front-end aponta para `http://127.0.0.1:8000`. Caso a API esteja em outro endereço ou porta, edite `VITE_API_URL` no arquivo `frontend/.env` e reinicie o servidor do Vite.

### Scripts disponíveis

- `npm run dev` — Inicia o servidor de desenvolvimento com hot reload.
- `npm run build` — Gera os arquivos otimizados para produção na pasta `dist/`.
- `npm run preview` — Visualiza localmente o build de produção.

## Fluxo rápido de teste

1. Cadastre uma conta de **Prestador** e outra de **Cliente** (use dados fictícios; o CPF deve conter 11 dígitos).
2. Entre como **Cliente**.
3. Na tela de busca, localize o prestador por especialidade ou bairro e envie uma solicitação com data futura.
4. Saia e entre como **Prestador**.
5. Abra **Meus serviços** e clique em **Aceitar** ou **Recusar** na solicitação recebida.
6. Entre novamente como **Cliente** para conferir a atualização do status.

## Observações e limites da integração atual

- **Expiração do token:** o token JWT expira em 60 minutos; caso alguma requisição retorne erro `401`, faça login novamente.
- **Ações de encerramento:** a API atual ainda não possui endpoints para concluir ou cancelar serviços, portanto essas ações não aparecem na interface.
- **Identificação do prestador nos pedidos:** a listagem de serviços da API retorna `prestador_id`, exibido como identificador nos cards de acompanhamento.
- **Paginação:** a busca carrega até 50 resultados por consulta (sem controles de página na interface atual).
- **CORS:** configurado no `backend/app/main.py` para `http://localhost:5173` e `http://127.0.0.1:5173`.