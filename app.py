from flask import Flask, jsonify, request

app = Flask(__name__)

lista_chamados = []
chamado_id = 0


@app.get("/")
def inicio():
    # Rota inicial
    return jsonify({"mensagem": "API funcionando"})

# CRUD - CREATE Read Update Delete 

@app.post("/chamados")
# Criar e retornar o chamado criado
def cadastrar_chamado():
    global chamado_id
    chamado_id += 1

    dados = request.get_json(silent=True) or {}

    chamado = {
        "id": chamado_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto",
    }

    lista_chamados.append(chamado)
    return jsonify(chamado), 201


@app.get("/chamados")
# Retornar todos os chamados
def listar_chamados():
    return jsonify(lista_chamados), 200


@app.get("/chamados/<int:chamado_id>")
# Retornar o chamado correspondente
def Consultar_Por_Id(chamado_id):
    # Retorna o chamado que tem id == chamado_id
    for chamado in lista_chamados:
        if chamado["id"] == chamado_id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404

# Atualizar os campos editáveis, preservar o ID e retornar o chamado atualizado
# Remover o chamado
