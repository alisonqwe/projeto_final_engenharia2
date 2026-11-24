from datetime import date, timedelta


def cadastrar_cliente(cliente, sufixo="1"):
    resposta = cliente.post(
        "/clientes",
        json={
            "nome": f"Cliente {sufixo}",
            "email": f"cliente{sufixo}@teste.com",
            "senha": "senha123",
            "contato": f"8599999{sufixo[-3:].zfill(3)}",
            "endereco": "Rua das Flores, 10",
            "cpf": f"{sufixo.zfill(11)}",
        },
    )
    assert resposta.status_code == 201, resposta.text
    return resposta.json()


def cadastrar_prestador(cliente, sufixo="1"):
    resposta = cliente.post(
        "/prestadores",
        json={
            "nome": f"Prestador {sufixo}",
            "email": f"prestador{sufixo}@teste.com",
            "senha": "senha123",
            "contato": f"8698888{sufixo[-3:].zfill(3)}",
            "endereco": "Avenida Central, 20",
            "bairro": "Centro",
            "cpf": f"{sufixo.zfill(11)}",
            "especialidade": "Eletricista",
            "disponibilidade": "Segunda a sexta",
            "descricao_profissional": "Atendimento residencial",
        },
    )
    assert resposta.status_code == 201, resposta.text
    return resposta.json()


def fazer_login(cliente, email, tipo_usuario):
    resposta = cliente.post(
        "/login",
        json={
            "email": email,
            "senha": "senha123",
            "tipo_usuario": tipo_usuario,
        },
    )
    assert resposta.status_code == 200, resposta.text
    return resposta.json()["token_acesso"]


def autorizacao(token):
    return {"Authorization": f"Bearer {token}"}


def test_cadastro_cliente_retorna_201_e_nao_expõe_senha(cliente_teste):
    cliente = cadastrar_cliente(cliente_teste)

    assert cliente["nome"] == "Cliente 1"
    assert cliente["email"] == "cliente1@teste.com"
    assert "senha" not in cliente
    assert "senha_hash" not in cliente
    assert "cpf" not in cliente


def test_cadastro_cliente_duplicado_retorna_409(cliente_teste):
    cadastrar_cliente(cliente_teste)

    resposta = cliente_teste.post(
        "/clientes",
        json={
            "nome": "Outro Cliente",
            "email": "cliente1@teste.com",
            "senha": "outra123",
            "contato": "85977776666",
            "cpf": "22222222222",
        },
    )

    assert resposta.status_code == 409
    assert "E-mail já cadastrado" in resposta.json()["detail"]


def test_login_valido_retorna_token_e_login_invalido_retorna_401(cliente_teste):
    cadastrar_cliente(cliente_teste)

    token = fazer_login(cliente_teste, "cliente1@teste.com", "CLIENTE")
    assert token

    resposta = cliente_teste.post(
        "/login",
        json={
            "email": "cliente1@teste.com",
            "senha": "senhaerrada",
            "tipo_usuario": "CLIENTE",
        },
    )
    assert resposta.status_code == 401
    assert resposta.json()["detail"] == "E-mail ou senha incorretos."


def test_busca_prestadores_com_filtros_retorna_resultado(cliente_teste):
    cadastrar_prestador(cliente_teste)

    resposta = cliente_teste.get(
        "/prestadores",
        params={"especialidade": "eletric", "bairro": "centro", "pagina": 1, "limite": 10},
    )

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
    assert resposta.json()[0]["especialidade"] == "Eletricista"


def test_cliente_solicita_servico_para_prestador(cliente_teste):
    cliente = cadastrar_cliente(cliente_teste)
    prestador = cadastrar_prestador(cliente_teste)
    token = fazer_login(cliente_teste, "cliente1@teste.com", "CLIENTE")

    resposta = cliente_teste.post(
        "/servicos",
        headers=autorizacao(token),
        json={
            "prestador_id": prestador["id"],
            "nome": "Troca de disjuntor",
            "endereco": "Rua das Flores, 10",
            "descricao": "Substituir disjuntor da residência",
            "data_inicial": (date.today() + timedelta(days=1)).isoformat(),
        },
    )

    assert resposta.status_code == 201
    assert resposta.json()["cliente_id"] == cliente["id"]
    assert resposta.json()["prestador_id"] == prestador["id"]
    assert resposta.json()["status"] == "PENDENTE"


def test_prestador_pode_aceitar_e_nao_pode_responder_duas_vezes(cliente_teste):
    cadastrar_cliente(cliente_teste)
    prestador = cadastrar_prestador(cliente_teste)
    token_cliente = fazer_login(cliente_teste, "cliente1@teste.com", "CLIENTE")

    solicitacao = cliente_teste.post(
        "/servicos",
        headers=autorizacao(token_cliente),
        json={
            "prestador_id": prestador["id"],
            "nome": "Instalação elétrica",
            "endereco": "Rua das Flores, 10",
            "descricao": "Instalar novas tomadas",
            "data_inicial": (date.today() + timedelta(days=2)).isoformat(),
        },
    )
    servico_id = solicitacao.json()["id"]
    token_prestador = fazer_login(cliente_teste, "prestador1@teste.com", "PRESTADOR")

    aceita = cliente_teste.patch(
        f"/servicos/{servico_id}/resposta",
        headers=autorizacao(token_prestador),
        json={"decisao": "ACEITAR"},
    )
    assert aceita.status_code == 200
    assert aceita.json()["status"] == "EM_ANDAMENTO"

    segunda_resposta = cliente_teste.patch(
        f"/servicos/{servico_id}/resposta",
        headers=autorizacao(token_prestador),
        json={"decisao": "RECUSAR"},
    )
    assert segunda_resposta.status_code == 409
    assert "já foi respondido" in segunda_resposta.json()["detail"]

